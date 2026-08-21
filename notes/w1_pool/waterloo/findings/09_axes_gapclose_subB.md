# 09_axes_gapclose — SUB-AGENT B — Waterloo Region
## AXIS: FOOD SECURITY WITH A DISABILITY HOOK (08_axes.md: "GAP — never swept; provider set named")

**Filter applied:** the hook, not the food bank. A generic emergency hamper with no disability
hook is routing knowledge, not a row. Qualifying = (1) delivery for someone who cannot get there,
(2) medically-tailored / special-diet, (3) an explicit disability stream or disability/ODSP
eligibility clause, (4) a special-diet-allowance navigation service, (5) food help delivered as a
funded discretionary benefit rather than as charity.

STATUS: IN PROGRESS — enumeration leg done (wwhealthline taxonomy, 8 nodes × 2 sub-regions);
own-site legs in progress.

---

# PART 1 — DISABILITY-KEYED FOOD PROGRAMMES (the axis proper)

## ⭐⭐ 1. Community Support Connections — Meals on Wheels
- **What it is:** volunteer-delivered hot meals five days a week plus bulk frozen meals, to the home.
- **Who runs it:** Community Support Connections (Meals on Wheels and More) — charity, community-support-services tier.
- **Which municipalities:** **Kitchener · Waterloo · Cambridge · North Dumfries** (index "Area Served"). Office in **Breslau (Woolwich Twp)**.
- **Catchment, in the source's words:** "Kitchener, Waterloo, Cambridge, North Dumfries"
- **Disability hook (QUOTED, from the Eligibility / Target Population field):** "**Older adults * adults 18 years and over with disabilities**"
  — i.e. an EXPLICIT adult-disability stream, NOT seniors-only. This is the single most important
  line on the axis: home-delivered meals here are open to an 18+ adult with a disability.
- **Ages:** 18 and over (for the disability stream).
- **Cost:** "Sliding scale"
- **How to apply:** "Call * no referral required" — 519-772-8787 ext 252
- **URLs:** `https://www.wwhealthline.ca/displayService.aspx?id=155118` **LOADED-OK** (200, 17,622 b) ·
  `https://communitysupportconnections.org/meals-on-wheels/` — see own-site leg below.
- **Contact:** 519-772-8787 ext 252 · fax 519-648-3737 · **mealsclient@cscmow.org** · 61 Woolwich St N, Box 29, Breslau ON N0B 1M0. Accessibility: "Wheelchair Accessible". Hours Mon-Fri 8:30am-4pm. (All from the healthline record.)
- **Currency evidence:** healthline record "last **completely** updated on **February 9, 2026**"; sibling `08_axes_subC.md` measured the org's own `/meals-on-wheels/` page `modified` **2026-08-10** via `wp-json`.
- **Confidence:** **HIGH** on existence, catchment and the disability eligibility clause.
- **Modality + provenance:** wwhealthline taxonomy node 10107 (Meal Delivery Services) + 10901 (Frozen Meals), both sub-regions.
- **Already carried?** `grep -ic 'community support connections' data/local_resources.csv data/programs.csv` → **0 / 0. NEW.**
- ⚠ **Domain trap inherited from `08_axes_subC.md`: `cscmow.org` is DEAD over TLS** (000) but the org still prints `@cscmow.org` email. Store `communitysupportconnections.org`.

## ⭐⭐ 2. Community Care Concepts of Woolwich, Wellesley and Wilmot Townships — Meals on Wheels
- **THE TOWNSHIP ANSWER ON THIS AXIS.** The three rural townships have their own delivered-meals body with a disability stream AND special diets.
- **What it is:** hot meals delivered Mon–Fri at lunch, plus frozen meals, with special diet types.
- **Who runs it:** Community Care Concepts — charity, community-support-services tier.
- **Which municipalities:** **Woolwich · Wellesley · Wilmot** (townships).
- **Catchment, in the source's words:** "Woolwich, Wilmot and Wellesley areas"
- **Disability hook (QUOTED):** "**Older adults and adults with disabilities**"
- **Medically-tailored hook (QUOTED):** "Hot meals delivered Mon-Fri at lunch time * frozen meals available * consist of soup, salad, entrée and dessert * **special diet types available**"
- **Cost:** "**Set fees * subsidies available**"
- **How to apply:** "Call * pre-registration required" — 519-664-1900 / toll-free 1-855-664-1900
- **URLs:** `https://www.wwhealthline.ca/displayService.aspx?id=209407` **LOADED-OK** · `www.communitycareconcepts.ca/mow.htm` — see own-site leg.
- **Contact:** 519-664-1900 · 1-855-664-1900 · fax 519-664-1944 · info@communitycareconcepts.ca · 929 Arthur St S, Elmira ON N3B 2Z2
- **Currency evidence:** healthline record completely updated **May 28, 2026**.
- **Confidence:** **HIGH**.
- ⚠ **`communitycareconcepts.ca` is a known TLS false-dead** (recorded in `07_browser.md`). Probe over http.
- **Already carried?** `grep -ic 'community care concepts' data/*.csv` → **0. NEW.**

## ⭐ 3. Community Care Concepts — Congregate Dining
- **Disability hook (QUOTED):** "**Older adults and adults with disabilities**"
- **Catchment:** "Woolwich and area". **Fees:** "Set fees". **Apply:** "Call * no referral required".
- **URL:** `https://www.wwhealthline.ca/displayService.aspx?id=209389` **LOADED-OK**. `communitycareconcepts.ca/congregate.htm`.
- **Currency:** record completely updated **May 28, 2026**. **Confidence:** HIGH.

## ⭐ 4. Region of Waterloo — Older Adult Health — Homemaking Support (INCLUDES MEAL PREPARATION)
- **Disability hook (QUOTED):** "**Older adults and adults with disabilities in the Waterloo Region who meet the financial criteria and need help in the home**"
- **Food relevance:** service description includes "**meal preparation**".
- **Catchment:** "**Waterloo Region**" (region-wide — all seven municipalities).
- **Cost:** "Set subsidized fee". **Apply:** "Call * no referral required * **in-home assessment required for service**".
- **URL:** `https://www.wwhealthline.ca/displayService.aspx?id=211431` **LOADED-OK**.
- ⚠ **It sits under "Older Adult Health" — the finder brief's measured trap (three in-scope 18+ Toronto programmes under `/seniors-services/` URLs). The eligibility prose says adults with disabilities, not 65+.** Age band needs an own-site read.
- **Currency:** record completely updated **February 17, 2026**. **Confidence:** MEDIUM pending the age band.
- **Sibling record 211456 "Home Support Services"** — same hook, adds "errands, shopping, **meal preparation**", updated **December 8, 2025**.

(more below — file re-saved as findings land)

## ⭐⭐⭐ 5. The Food Bank of Waterloo Region — HAMPER DELIVERY SERVICE (+ evening locker pickup), via the Centralized Food Assistance Outreach line
**THE SINGLE MOST IMPORTANT FIND ON THIS AXIS.** The region's food-bank network DOES have a
delivery route for people who cannot physically get to a program, it is region-wide, it runs off
ONE phone number, and it is prioritised by physical inability — i.e. it is functionally
disability-keyed even though the word "disability" is never used.
- **What it is:** a hamper delivery service to the home, plus an after-hours refrigerated-locker pickup, both arranged through a single centralized line that also does the referral to a local program.
- **Who runs it:** The Food Bank of Waterloo Region (charity; the region's central food hub for the **Community Food Assistance Network**).
- **Which municipalities:** **all seven** — the Network is described as covering "Cambridge, Kitchener, Waterloo, and the surrounding townships" and "every city and township in Waterloo region". ⚠ The **evening locker** is **Kitchener only** ("an evening hamper pickup service **in Kitchener**").
- **Catchment, in the source's words:** "The Network ensures that children and adults in **every city and township in Waterloo region** have access to essential food support close to home."
- **⭐ DISABILITY HOOK — QUOTED VERBATIM from the `/find-food/` FAQ:**
  > "**What if I can't physically get to my designated program?** The Food Bank is pleased to offer a **hamper delivery service**. To request support through our hamper delivery service, call our Centralized Food Assistance Outreach line at 519.743.5576 extension 340 or email needfood@thefoodbank.ca. **Please note that priority is given to households that are physically unable to visit a program in person.**"
  And, on the locker: "**Note: Priority is given to households that are unable to access food hampers during regular hours.**"
  ⚠ **Read honestly: the hook is FUNCTIONAL, not diagnostic.** There is no ODSP clause and no disability category. "Physically unable to visit a program in person" is exactly the family we serve, and it is a *priority* rule rather than an eligibility gate. A verifier should carry it as **food delivery for people who cannot get there**, not as a disability programme.
- **Ages:** not stated; the Network is described as serving "children and adults".
- **Cost:** free.
- **How to apply:** call **519.743.5576 extension 340** (Mon–Fri 9 a.m.–noon; closed weekends and holidays), or email **needfood@thefoodbank.ca**, or the site's live chat.
- **URLs:** `https://www.thefoodbank.ca/find-food/` **LOADED-OK** (200, 38,201 b) · `https://www.thefoodbank.ca/community-food-assistance-network/` **LOADED-OK** (37,776 b) · `https://www.thefoodbank.ca/our-programs/mobile-pantry/` **LOADED-OK** · `https://www.thefoodbank.ca/our-programs/perishable-hamper-line/` **LOADED-OK** · ⚠ `https://www.thefoodbank.ca/find-help/` and `/get-help/` both **404** (guessed paths — the real one is `/find-food/`).
- **Contact:** 519.743.5576 ext 340 · needfood@thefoodbank.ca · 50 Alpine Court, Kitchener ON N2E 2M7 (address from the wwhealthline record 214188).
- **Currency evidence:** `/find-food/` is live and its sibling pages carry `wp-json` `modified` dates of **2026-07-24** to **2026-08-17**; the site's newest blog post is **17 August 2026** ("Your guide to making food security a priority this municipal election").
- **Confidence:** **HIGH** on the delivery service, the number and the priority rule. **MEDIUM** on how a disabled applicant is actually assessed (no published criteria).
- **Modality + provenance:** wwhealthline node 10572 named the Food Bank → own-site leg → `sitemap_index.xml` → `/find-food/` FAQ (the delivery clause is in a collapsed FAQ, not on the front page).
- **Already carried?** `grep -ic 'food bank' data/local_resources.csv` → **0**; `data/programs.csv` → 2 (both non-Waterloo context). **NEW.**

## ⭐⭐ 6. Community Food Assistance Network — the 63-member agency roster + a 47-point program map (BOTH pulled first-party, zero search cost)
- **What it is:** the Food Bank's member network — "**61 organizations / 120+ food assistance programs**" by its own count; the `wp-json` custom post type returns **63** agency-partner records.
- **⭐ THE ENUMERATION INSTRUMENT (record it for the verifier and for future areas):**
  - **`https://www.thefoodbank.ca/wp-json/wp/v2/agency-partner?per_page=100`** — **LOADED-OK**, `X-WP-Total: 63`, `X-WP-TotalPages: 1` (so **not capped**). Tagged by service type: *Food hampers (39) · Community meals (21) · Nutritional outreach (17) · Shelter and residential meals (11) · Cambridge Food Bank satellite (2)*.
  - **`https://www.thefoodbank.ca/wp-json/wpgmza/v1/markers`** — **LOADED-OK**, **47 markers**, each with address, days, hours, phone and a catchment sentence. This is the JS-only referral map's data source (WP Google Maps plugin). ⚑ The brief's rule "a JS-only search box is a REST endpoint you have not found yet" fired exactly.
  - ⚠ **47 markers vs the site's own "120+ programs" claim — the public map is NOT the whole network.** Do not read the map as an enumeration.
- **⭐⭐ WHAT THE ROSTER REVEALS THAT NO FOOD SEARCH WOULD: nine DISABILITY-SERVING agencies are food-bank member agencies**, i.e. a disabled person's own support agency is a food distribution point:
  **Traverse Independence** (acquired brain injury / physical disability supportive living) — tagged *Community meals, Food hampers* · **Thresholds Homes and Supports** (mental-health supportive housing) — *Nutritional outreach* · **Indwell** (supportive housing) — *Food hampers* · **Supportive Housing of Waterloo (SHOW)** — *Food hampers* · **Starling Community Services** (formerly Lutherwood) — *Shelter and residential meals* · **Camino Wellbeing + Mental Health** — *Food hampers* · **Porchlight Counselling + Addiction Services** — *Nutritional outreach, Shelter and residential meals* · **Thrive HIV Prevention & Support** — *Food hampers, Nutritional outreach* · **KW Underhill Residential Home** — *Shelter and residential meals* · plus **Langs Community Health Centre** (Cambridge CHC) — *Food hampers, Nutritional outreach*.
  ⚠ **This is a ROSTER fact, not a programme description.** The agency-partner pages carry **name + logo only** — no eligibility, no hours, no service text (measured: 10 pages fetched, all ~26.8 KB, all identical boilerplate). **A verifier must confirm each on the agency's own site before shipping any of them as a food row.** What it establishes is the ROUTE: a client of these disability agencies can get food through the agency itself.
- **⭐ A TOWNSHIP BODY THE HEALTHLINE DOES NOT LIST: `Wellesley Food Cupboard`, 146 David Street, Wellesley, 519.616.0114** — "Open the first and third Thursday of the month… Hamper program available for residents of Wellesley Townshi[p]". **It is absent from the wwhealthline "Food Banks" leaf for both sub-regions.** ⚑ Concrete measurement that one index is not the network.
- **URLs:** all **LOADED-OK** as above. **Already carried?** none of these bodies appear in `data/`.

## 7. Region of Waterloo / City of Waterloo congregate + grocery services — ⛔ NOT disability-keyed (recorded so nobody re-sweeps)
- **Waterloo Region — Community Dining** (healthline 209390, updated **2026-06-08**): eligibility "**Older adults**" only. $8/meal. Notable anyway: "*accommodation for **special dietary needs***".
- **City of Waterloo — Congregate Dining** (215006, **2026-06-15**): "Older adults". $8/meal. "accommodations available for special dietary needs".
- **City of Waterloo — Grocery Shopping** (215008, **2026-06-15**): "Older adults". $10/shopping trip. Volunteer shoppers.
- **Fairview Seniors Community — Congregate Dining / Nursing Home Without Walls** (209391 / 226385): "Older adults" / "Older adults aged **55 years and older**".
- **VERDICT:** these are **seniors-gated** and therefore out of the 0–65 population **except** where a 55–65 adult qualifies at Fairview. Recorded as checked, not as candidates.
