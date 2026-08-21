# 09_axes_gapclose — SUB-AGENT A (model: claude-opus-5, named explicitly by parent)
# AXIS: HOME-DELIVERED MEALS — Waterloo Region (Cambridge, Kitchener, North Dumfries,
# Waterloo, Wellesley, Wilmot, Woolwich)
# STATUS: IN PROGRESS — re-saved as findings land. 2026-08-21.

`08_axes.md` labelled this axis **"PARTIAL: the seniors-only-vs-disability test never applied."**
Confirmed by inspection: `08_axes_subA.md` names home-delivered meals as its axis 4 in its own
header, then **stops after axis 3** — the file has no meals section at all (`grep -n -i 'meal'
08_axes_subA.md` returns only a header line and one incidental "meal preparation" quote inside a
Vision Loss Rehabilitation record). **The test was never run. This file runs it.**

---
---

# ⭐⭐ FINDING 1 — THE CONTRADICTION IN THE BRIEF IS RESOLVED, AND IT RESOLVES *TOWARD SCOPE*

The parent flagged that Community Care Concepts' **mission statement** says *"seniors and special
needs clients"* while its **sibling service pages** narrow to *"the senior"* / *"older adult"*, and
asked for quoted prose from both sides. Here is both sides, and the answer is **service-by-service,
not organisation-wide**:

| CCC page | its own eligibility words | disposition |
|---|---|---|
| `/index.htm` (Mission) | "This enables **seniors and special needs clients** to remain as independent as possible in their own homes." | broad |
| **`/mow.htm` — Meals on Wheels** | "supplies hot and frozen meals for a minimal fee **to residents** to help them live independently in their own homes." | ⭐ **NO AGE GATE AND NO 'SENIOR' WORD ANYWHERE ON THE PAGE** |
| **`/congregate.htm` — Congregate Dining** | "a community based meal service that is intended to increase opportunities for nutritional and social support for **seniors and disabled adults**." | ⭐ **EXPLICIT DISABILITY LIMB, NO AGE FLOOR** |
| `/homemaking.htm` — Homemaker Services | "the Program Coordinator matches a homemaker with **the senior**" | narrows |
| `/homeatlast.htm` — Home at Last | "If you are an **older adult** and are being discharged from hospital…" | narrows |
| `/seniorday.htm` — Seniors Day/Alzheimer's | branded seniors | narrows |

⚑ **THE MEASURED LESSON, and it is exactly the Ottawa pattern the parent warned about:** the same
organisation carries **both shapes on different pages**, and **the two MEAL services are on the
broad side while the personal-support services are on the narrow side.** An agent that read
`/homemaking.htm` or the "Seniors Day" branding and generalised to the organisation would have
written this axis off as seniors-only. **It is not.** Both CCC meal services are in scope.

## Community Care Concepts — Meals on Wheels (hot + frozen)
- **What it is:** Volunteer-delivered hot lunches (Mon–Fri) and frozen meals for evenings/weekends, with a safety check at the door, for residents of the three western townships who cannot cook for themselves.
- **Who runs it:** Community Care Concepts of Woolwich, Wellesley and Wilmot — independent non-profit, volunteer-based (charity tier).
- **Which municipalities:** **Woolwich, Wellesley, Wilmot.** ⚠ **NOT North Dumfries** (see the catchment quote — North Dumfries is not named, and it is served by Community Support Connections instead).
- **Catchment (source's words):** "Community Care Concepts provides high quality support services throughout the **Townships of Woolwich, Wellesley and Wilmot**." (`/index.htm`, LOADED-OK)
- **Disability hook (QUOTED — this is the axis-closing quote):** `/mow.htm` states the service is **"to residents"** with **no age floor and no reference to seniors of any kind**; the organisation's mission places it as serving "seniors and **special needs clients**". The narrowing words ("the senior", "older adult") that appear on `/homemaking.htm` and `/homeatlast.htm` **do not appear on `/mow.htm` at all.** Verified by full-text scan of the retrieved page, not by rendered text.
- **Ages:** **NONE PUBLISHED.** Stated as a positive finding, not an omission: the page carries no age criterion.
- **Cost / value:** "for a **minimal fee**" — ⚠ **no dollar figure is published anywhere on the site.** Absence stated at the grain of the whole site.
- **Service detail (verbatim):** "Our hot meals consist of soup, salad, and entrée and dessert. Hot meals are available **Monday to Friday at lunch time**. **Frozen meals are available for evening and weekend meals.** Some **special diets** can also be accommodated such as **diabetic, minced, low fat, low cholesterol**, etc. ask for details." · "Meals on Wheels are delivered by volunteers that also provide **friendly contact and a security check to clients who are homebound**. Meals **will not just be left at your door** for food safety reasons. If we have not been notified that you will not require a meal and there is no answer we will try to get in touch with you or an **emergency contact**." · "This can be **short or long term**. This can take **approximately two days** to set up."
- **How to apply:** phone 519-664-1900 / 1-855-664-1900. ~2 days to start.
- **URLs:** `http://www.communitycareconcepts.ca/mow.htm` — **LOADED-OK (HTTP 200, 5,426 bytes, `http://` ONLY)**. Parent `http://www.communitycareconcepts.ca/index.htm` — **LOADED-OK (200, 6,302 bytes)**. ⚠⚠ **`https://` on this host = TLS reset (`curl: (35)`), re-confirmed by me today. Store the `http://` URL.**
- **Contact:** 929 Arthur St. S., Elmira, ON N3B 2Z2 · 519-664-1900 · toll-free 1-855-664-1900 · info@communitycareconcepts.ca (`/contact.htm`)
- **Currency evidence:** ⚠⚠ **WEAK AND KNOWN-BAD.** `07_browser.md` measured the same Wayback content digest on all 25 captures 2016-02-24 → 2026-01-14 — a **byte-identical decade**. The prose is published but is **not** evidence of current fees or menu. **A verifier must phone 519-664-1900 before shipping any fee.**
- **Confidence:** **HIGH** that the page states no age gate (that is the finding, and it is a fact about the published text). **LOW** on fees/menu currency.
- **Modality + provenance:** 09_axes_gapclose subA — direct `curl --compressed` on `http://` after the brief flagged `/mow.htm` as the first target; `07_browser` had reached the page LOADED-OK but never extracted it.
- **Already carried?** **No.** `grep -i 'Community Care Concepts' data/local_resources.csv data/programs.csv` → 0 hits.

## Community Care Concepts — Congregate Dining
- **What it is:** A monthly sit-down community meal in the townships, September to June, with social activities and information alongside the food.
- **Who runs it:** Community Care Concepts (as above).
- **Which municipalities:** Woolwich, Wellesley, Wilmot ("**in the townships**").
- **Disability hook (QUOTED, and it is the strongest on the axis):** "Congregate Dining is a community based meal service that is intended to increase opportunities for nutritional and social support for **seniors and disabled adults**." ⭐ **A named disabled-adult limb with NO age floor attached to it.**
- **Ages:** none published.
- **Cost:** "There is a **fee** for this program." No figure published.
- **Schedule (verbatim):** "offered **once a month from September to June** in the townships."
- **How to apply:** 519-664-1900.
- **URLs:** `http://www.communitycareconcepts.ca/congregate.htm` — **LOADED-OK (200, 4,986 bytes, http only)**.
- **Currency:** same decade-frozen warning. LOW.
- **Confidence:** HIGH on the eligibility text; LOW on schedule currency.
- **Already carried?** No (0 hits).
- ⚠ **Not home-DELIVERED** — it is congregate. Recorded here because it is the same organisation's meal programme and because it carries the axis's clearest disability quote; a verifier may class it as recreation/food-security rather than meals.

## ⚠ A NAME CORRECTION FOR THE PARENT'S BRIEF (both sides quoted, per the finder brief's rule)
- **The brief's claim:** "Community Care Concepts **of Hespeler, Kitchener, Waterloo,** Wilmot, Wellesley and Woolwich".
- **The source's words** (`/index.htm`, LOADED-OK today): "Community Care Concepts provides high quality support services throughout the **Townships of Woolwich, Wellesley and Wilmot**." Hespeler, Kitchener and Waterloo appear **nowhere** on the site.
- **Disposition:** the operating catchment is the **three western townships only**. Do not attribute Kitchener/Waterloo/Cambridge-Hespeler meals to this body. (A longer historical legal name may exist in the charity register; that would not change the published catchment.)

---
---

# ⭐⭐⭐ FINDING 2 — THE AXIS-CLOSING FIND: CSC MEALS ON WHEELS HAS A STRUCTURED MINIMUM AGE OF **18**, AND THE WEBSITE NEVER SAYS SO

**This is the single most valuable thing in this file.** Community Support Connections' public
website markets Meals on Wheels in seniors language ("**older adults** and persons with different
abilities", "*I'm 89 years old now*" testimonial) and states eligibility only as *"**Qualifying
residents** of Kitchener, Waterloo and Cambridge"* — a phrase that tells a caregiver nothing and
reads, in context, as seniors-only.

**Its actual intake system says otherwise.** The website's own REGISTER NOW button points at
`https://search.caredove.com/org/service/2900/request`. That page is a Next.js app; its embedded
flight payload carries the live service record, including a **machine-readable eligibility array**:

```json
"eligibility":[{"value_code":"min-age-days","value_number":"6570",
                "value_text":{"en":"Minimum age","fr":"Âge minimum"},
                "eligibility_age_display_unit":"years"}]
```

**6570 days ÷ 365 = 18 years.** The eligibility array contains **exactly one entry** — a minimum
age of 18. **There is no maximum age, no seniors clause, and no diagnosis requirement anywhere in
the record.** Caredove's own UI labels for these fields are `"serviceServing":"Target Population"`
and `"serviceEligibility":"Eligibility Criteria"` — this is the operator-maintained intake gate,
not marketing copy.

⚑ **THE GENERALISABLE METHOD, and it is worth more than this one row:** when a service's public
page states eligibility only in vague or seniors-flavoured prose, **the booking widget behind its
"Register"/"Refer" button is a structured eligibility record.** Caredove backs a large share of
Ontario community-support intake. `curl` the `/org/service/<id>/request` URL and parse the
`self.__next_f.push` flight chunks — **it costs zero WebSearch budget and it returns the real gate.**
⚠ **And note the near-miss:** `https://search.caredove.com/api/service/2900` returns a **clean
HTTP 200 of 14,716 bytes** that is the Next.js shell, not an API — a textbook verified-by-status
false positive. The payload is in the `/request` page, not at a guessed `/api/` path.

## Community Support Connections — Meals on Wheels (hot + frozen), Kitchener · Waterloo · Cambridge · North Dumfries
- **What it is:** Hot lunches cooked daily by Red Seal chefs in the agency's own inspected kitchen and delivered weekday middays by a volunteer who also does a safety check, plus bulk frozen meals for evenings and weekends.
- **Who runs it:** Community Support Connections — Meals on Wheels and More. Non-profit, **charitable registration 12962-1298-RR0001** (quoted from `/about/`). Charity tier; a Ministry/Ontario Health–funded community support services agency.
- **Which municipalities:** ⚠ **READ BOTH LINES ON THE PAGE — THEY DISAGREE.** The eligibility line says "Qualifying residents of **Kitchener, Waterloo and Cambridge**"; the delivery line, three paragraphs lower, says "Delivery options are available in **Cambridge, Kitchener, North Dumfries, and Waterloo**." **North Dumfries appears in the delivery sentence and is missing from the eligibility sentence.** Take the delivery sentence — it is the operational one, and North Dumfries is otherwise unserved (Community Care Concepts explicitly does **not** cover it).
- **Catchment (source's words):** "Delivery options are available in **Cambridge, Kitchener, North Dumfries, and Waterloo**." (`/meals-on-wheels/`, LOADED-OK, modified **2026-08-10**)
- **Disability hook (QUOTED):** Organisation level, `/about/` (modified 2025-12-24): "Our client-centred approach ensures we offer personalized care that helps **older adults and persons with different abilities** live a healthy life in the comfort of their homes." — a **named disability limb with no age qualifier attached to it**. And the operative gate, from the intake record: **minimum age 18, no upper bound, no diagnosis criterion.** ⭐ **The 18-year floor is what settles the seniors-only test for this body: an adult with a disability at any age from 18 is eligible.**
- **Ages:** **18+ (structured field, `min-age-days: 6570`). No maximum.** ⚠ **Not published in prose anywhere on the website** — it exists only in the intake record. ⚠ **Under-18 is therefore EXCLUDED** — a real limit for a family with a disabled child, and worth stating on the row.
- **Cost / value:** Sliding scale. `/fees/` (modified 2026-05-14): "Effective **July 1st 2019**, we have **seven different fee levels based on client income**. **Income verification is not a requirement** to receive Community Support Connections' services; however, if you choose to not share your income information, **you will be charged the standard fee.**… Once your income has been verified, your approval **covers all programs for at least one year**." Intake record: "Fees vary based on client income from **line 150 of income tax return**. A connector will do an income assessment to determine the fee level." ⚠⚠ **NO DOLLAR FIGURE FOR MEALS IS PUBLISHED ANYWHERE.** The meals page says "*Please see the fees page for pricing information*"; **the fees page contains no meal prices, no table, no PDF and no links at all** (verified against the raw `wp-json` HTML: zero `href`, zero `<table>`, zero `.pdf`). It lists only Independent Contractor homemaking rates ($24/hr light, $26 heavy, $28 crisis; yard/maintenance/snow $22/hr on client equipment, $25–30 own equipment). **A caregiver following the site's own instruction reaches a dead end.** Record this as a published-circular-reference defect, not as "fees unknown".
- **How to apply (from the intake record, verbatim):** "**Call our office to complete an intake over the phone** to provide required information including delivery address and dietary requirements. **Meals can be started within two business days.** A **Community Connector will conduct an in-home visit within the first few weeks** of service." Service status: "**Available with 4-7 day's notice**." Online self-referral: `https://search.caredove.com/org/service/2900/request`.
- **Diet accommodation (verbatim, intake record):** "**Low salt \"cardiac\" diet and minced or pureed meals available upon request.**" ⭐ **Minced and pureed matters directly to this population — dysphagia is common in cerebral palsy, ALS, MS, stroke and advanced neuromuscular disease, and it is the single most useful operational fact on this row.** The website page says only "diabetic, dietary restrictions and preferences wherever possible".
- **Service detail (verbatim, website):** "Meals are delivered at any time between **11am–1pm Monday to Friday**." · "**four-week rotating menu**" for hot; frozen "delivered in bulk". · "You can order the **full meal, including the entree, soup and dessert, or the entree only** depending on your need, appetite and budget." · If not home: "the volunteer will bring the meal back to the office, at which time we will start **phoning your emergency contacts**… we can put the meal in your fridge if the door is unlocked or we can deliver the meal to a **next door neighbour** but **we cannot leave food outside**."
- **Billing (verbatim):** "You will be **billed monthly**. You can send in a cheque with one of our Meals on Wheels volunteers, set up for **automatic withdrawal** or call the finance department at **519-772-8787 ext 207** to pay with a **credit card or e-transfer**."
- **URLs:**
  - `https://communitysupportconnections.org/meals-on-wheels/` — **LOADED-OK**, `modified 2026-08-10T14:30:06`
  - `https://communitysupportconnections.org/fees/` — **LOADED-OK**, `modified 2026-05-14`
  - `https://communitysupportconnections.org/nutrition/` — **LOADED-OK**, `modified 2024-05-08`
  - `https://communitysupportconnections.org/about/` — **LOADED-OK**, `modified 2025-12-24`
  - `https://search.caredove.com/org/service/2900/request` — **LOADED-OK (200, 22,320 bytes; data in the Next.js flight payload, NOT in rendered text)**
  - Hot menu: `https://drive.google.com/file/d/1MBRHseh6-LvP0l97bMORfrJ4qPo8bJuc/view` · Frozen menu: `https://drive.google.com/file/d/1VH8ZW_WeiTbyDMMm4TNCeosuDPJgOxdL/view` (linked from the meals page; Google Drive, not fetched)
  - ⚠ `https://www.communitysupportconnections.org/wp-json/…` **301s to the apex** `communitysupportconnections.org` — a non-followed `curl` returns a 162-byte redirect that reads as a failure. **Use `-L` and the apex host.**
- **Contact:** **1 (519) 772-8787 ext. 252** (meals) · finance ext. 207 · fax 1 (519) 648-3737 · **info@cscmow.org** · frozen-order/client email **mealsclient@cscmow.org** · office hours **Mon–Fri 8:30am–4:00pm** (all from the Caredove intake record; the meals email also on the website page). ⚠ **Address discrepancy to flag for the verifier:** the intake record's location is "**P.O Box 29, 61 Woolwich St N, Woolwich, ON N0B 1M0**", which is a *Woolwich township* address for a Kitchener-Waterloo-Cambridge agency. Both sides recorded; a verifier should confirm the operating address against `/contact/`.
- **French:** the intake record carries `"name":{"fr":"La Popote roulante"}` — **the service is registered bilingually**, relevant to the francophone axis.
- **Currency evidence:** ⭐ **STRONG, and the best on this axis.** WordPress `modified` date on the meals page is **2026-08-10 — eleven days before this sweep**; the fees page 2026-05-14; the intake record is `"active":"active"` with live appointment settings. Contrast with Community Care Concepts' byte-identical decade.
- **Confidence:** **HIGH.** First-party site + first-party intake system agreeing, both dated within the last four months, structured eligibility field.
- **Modality + provenance:** 09_axes_gapclose subA — WordPress `wp-json/wp/v2/pages?per_page=100` enumerated all 57 pages with real paths and `modified` dates (zero WebSearch cost), then the meals page's own REGISTER NOW href led to the Caredove record.
- **Already carried?** **No.** `grep -i 'Community Support Connections' data/local_resources.csv data/programs.csv` → **0 hits**.

## Community Support Connections — Grocery Shopping (the meals axis's sibling, and it hands us a NEW ORGANISATION)
- **What it is:** A volunteer either shops from your list and delivers to your door, or drives you to the store and shops alongside you.
- **Who can benefit (quoted):** "**People who have limited alternatives to get their groceries and need the service to live independently in their own homes.**" ⭐ **A functional-need test with NO age gate and no seniors language at all** — this is squarely usable by a working-age adult with a mobility or cognitive disability.
- **Which municipalities (quoted):** "Shopping options are available in **Cambridge, Kitchener, and North Dumfries**. **If you live in Waterloo, we can connect you to Waterloo Home Support's shopping program.**" ⚠ **Note the inverse geography from Meals on Wheels — Waterloo is EXCLUDED from grocery shopping and referred out.**
- **Cost:** "Clients are also billed a **service fee of $9.00–$27.00 per shop**, which is billed separately at the end of each month." Payment: cash up front (any preferred store) or card/e-transfer/pre-authorised (limited to "the closest **No Frills, Real Canadian Superstore, Zehrs, Freshco, or Food Basics**").
- **URL:** `https://communitysupportconnections.org/grocery-shopping/` — **LOADED-OK**, `modified 2025-01-13`.
- **Currency:** "We are honoured to have our Grocery Shopping program be awarded for Grocery Pick-up and Delivery in the **Record Readers' Choice Awards**" — a dated-ish external artifact.
- **Confidence:** HIGH.
- ⭐ **THE LEAD IT HANDS US: "Waterloo Home Support" is named by a third party as the body covering the CITY OF WATERLOO** — see Finding 3. This satisfies the finder brief's "reach org domains from a third-party link" rule.
- **Already carried?** No.
