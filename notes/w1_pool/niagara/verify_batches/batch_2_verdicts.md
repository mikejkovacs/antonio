# Niagara — verify batch 2 verdicts

Verifier pass, 2026-08-22. 44 rows. Method: bulk parallel `curl` with a complete browser header set
(parent AND child URLs fetched separately), local text extraction and grep; repo `grep` against
`data/local_resources.csv` + `data/programs.csv` before accepting any Niagara-local door for a
Hamilton-shared system; finder files opened where the register row was lossy.

**Standing rules applied to every row in this batch**
- O. Reg. 272/25 designates **Port Colborne and Welland only**; the FLSA Schedule was repealed
  2026-01-01. No other Niagara municipality is designated.
- `nrh.ca` → niagararegion.ca (NRH absorbed). The regional health line is `hnhbhealthline.ca`;
  there is no `niagarahealthline.ca`.
- Five systems are shared with Hamilton (DSO/DSOHNR, Passport, home care/HNHB, ACSD, Employment
  Ontario/Fedcap). Checked before every candidate: no Niagara-local door authored for any of them.
- Today is **2026-08-22**. Voyago's specialized-transit contract (expires 2026-08-31) has **not**
  expired.

---

### N012 Municipal Fee Assistance Program (City of Niagara Falls)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Niagara Falls, a municipal corporation; page served from the City's own
     domain, and the apply form from the City's own `surveys.niagarafalls.ca` Snap Survey instance.
     Governmental by definition. PASS.
  2. *URLs* — parent `/recreation-culture-and-community/recreation-programs-and-facilities/` and
     child `/…/municipal-fee-assistance/` both fetched separately: child **200, 130,141 B**,
     real body. Apply form `https://surveys.niagarafalls.ca/s3/Municipal-Fee-Assistance-Program-2025`
     **200, 8,259 B** — the finder extracted this link but did **not** fetch it; I did, and it is
     live and serving the form despite the `-2025` in the slug. PASS.
  3. *Catchment* — verbatim "You live in Niagara Falls, Ontario." Single municipality. PASS.
  4. *In-population* — ⚠ **as the finder said, there is NO disability eligibility route.** The only
     disability language is the mid-year re-application invitation. This is an income test
     (household income below the federal LICO). Ships as an **affordability route**, not a
     disability programme. PASS on that framing only.
  5. *Contact* — 905-356-7521 · service@niagarafalls.ca · 4310 Queen St. Consistent with the City's
     general service line. PASS.
  6. *Currency* — 2026 site footer; site-root sitemap `lastmod` 2026-08-20. The LICO table is
     labelled **2024** on a page live in 2026 — the finder's own medium-confidence flag, confirmed.
     PASS (thin on the LICO vintage).
- **What moved:**
  - ⭐ **A hard annual deadline the register row does not carry, verbatim from the live page:**
    *"Applications will be accepted until the end of January each year. The subsidy period runs
    from May until the following April."* The register captured value, documents and turnaround
    but not the window — and the window is the fact that decides whether a family gets anything.
  - ⭐ **Annual re-application, verbatim:** *"You must apply annually. Approval of a previous
    application does not guarantee funding in a future year."* Not in the register row.
  - **The LICO thresholds are published and should be carried** (2024 before-tax): 1 person
    $26,759 · 2 $33,312 · 3 $40,953 · 4 $49,724 · 5 $56,395 · 6 $63,605 · 7+ $70,815. The register
    row references LICO but carries no figures.
  - **Apply form confirmed live** (finder had not fetched it).
  - Everything the finder did state — 50% off, four programs a year one per season, free family
    Activity Pass, no cash to the family, non-transferable, non-retroactive, 5–7 business day
    review, the three document classes — read back **exactly** off the live page. Nothing refuted.
- **Catchment, per municipality:** Niagara Falls **only** (1 of 12). No claim beyond it.
- **Dated facts:** *"Applications will be accepted until the end of January each year; the subsidy
  period runs from May until the following April"* — phrase it as a recurring annual window, not as
  a single date. A family reading this in **August 2026** is inside the May 2026–April 2027 subsidy
  period but **past** the January 2026 application deadline for it; the next application window
  closes **end of January 2027** for the May 2027–April 2028 period. The LICO figures must be
  carried as *"the City states it uses the 2024 before-tax LICO"* — not as current-year figures.

---

### N023 Snow Removal Program (City of St. Catharines)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of St. Catharines, municipal. PASS.
  2. *URLs* — programme page **200, 103,396 B**; operations page
     `/roads-parking-and-traffic/snow-removal/sidewalk-snow-removal/` **200, 111,064 B**; the
     application PDF `stcatharines-ca.govstack.com/media/drqinoyg/2023-sidewalk-snow-removal-application.pdf`
     **200, 596,400 B, application/pdf** — live, and it is the only link the page offers.
     ⚠ **A THIRD page exists that the finder did not report:**
     `/community-services-and-supports/senior-assistance-programs/snow-removal-program/` — **200**,
     and its body is **byte-for-byte the same programme**, disability-gated, filed under
     *Senior Assistance Programs*. PASS.
  3. *Catchment* — verbatim *"Reside in a single family, semi-detached or duplex dwelling **in the
     city's urban area**, and be the owner of such residence."* Renters out; rural St. Catharines
     out. Confirmed on the live page. PASS.
  4. *In-population* — verbatim *"Have a disability that, in the opinion of your physician, makes
     you incapable of carrying out snow removal."* No age gate. Squarely 0–65. PASS.
  5. *Contact* — Citizen's First 905-688-5600 · CitizensFirst@stcatharines.ca · 50 Church St., PO
     Box 3012, St. Catharines L2R 7C2. Read off the page's own Contact Us block — **and note the
     mailing address on the page is "50 Church St., PO Box 3012"**, where the register row has
     "Citizen's First – 2nd Floor, 50 Church Street". Both are the City's; carry the PO Box for
     mail. PASS.
  6. *Currency* — page live and current; form filename still `2023-`. The programme page carries no
     date. Weak-but-sufficient. PASS.
- **What moved:**
  - ⭐⭐ **THE DEADLINE, which the register row does not carry at all and the finder logged as
    MEDIUM/self-contradictory: the live page states it plainly — *"Applications are due annually by
    November 30."*** That single line resolves the finder's open question and is the most
    consequential fact on the row. A family told about this programme in December has missed it.
  - ⭐ **The finder's flagged "wording drift" is resolved in the finder's favour, from a source the
    finder did not read.** The City publishes the *identical* programme under
    `/senior-assistance-programs/`, and even there the eligibility is *"Have a disability that…
    makes you incapable"* — i.e. **there is no seniors stream.** The "seniors **or** individuals
    with physical disabilities" phrasing on the operations page is loose copy, not a second route.
    Carry the disability test; do not tell a senior without a disability they qualify.
  - **The exclusion list, verbatim and it is the thing families get wrong:** *"The program does not
    include the removal of snow from: Windrows created by the snowplow · Driveways or walkways
    leading to your home."* The register row asserts this in prose; it now has the source's words.
  - Nothing refuted. The physician's statement, the household test, the ownership test, the urban-
    area test, the waiver and the mail/in-person route all read back exactly.
- **Catchment, per municipality:** St. Catharines **only**, and **only its urban area** — a
  sub-municipal exclusion. 1 of 12, minus its own rural fringe.
- **Dated facts:** *"Applications are due annually by November 30"* — a **recurring** annual
  deadline, so phrase it as *"applications are due by 30 November each year; for the 2026–27 winter
  that deadline has not yet passed"* (today 2026-08-22). Do **not** write "the deadline was
  November 30." The application PDF's `2023-` filename is a **filename**, not an expiry — the form
  content carries no year and the page links it as current.

---

### N030 Niagara Transit Plus (NT+) microtransit
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Niagara Transit Commission (the amalgamated regional transit body). Two independent
     governmental surfaces: the Town of Grimsby's own page, and the Commission's own site. PASS.
  2. *URLs* — Grimsby page `grimsby.ca/living-in/transportation/` **200, 99,684 B**. ⚠ **I went
     looking for the operator's own page and found a domain move the finder did not report:
     `https://www.niagararegion.ca/transit/niagara-transit-plus/default.aspx` and
     `niagararegion.ca/transit/specialized/` BOTH 301 to `https://nrtransit.ca/`.** The live
     canonical pages are `https://nrtransit.ca/microtransit/` (**200**) and
     `https://nrtransit.ca/rider-information/accessibility/` (**200**). Any carried
     `niagararegion.ca/transit/…` URL in Layer 1 needs repointing to `nrtransit.ca`. PASS.
  3. *Catchment* — verbatim, Grimsby's page: *"This service allows residents to travel anywhere
     within Grimsby, Lincoln, Pelham, Wainfleet, and West Lincoln, and to connect to conventional
     transit at the St. Catharines Bus Terminal, Welland Bus Terminal, and Port Colborne City
     Hall."* Corroborated on `nrtransit.ca/microtransit/` with a worked example — *"A rider in
     Pelham books a trip to a medical appointment in Grimsby"* and *"A rider in Wainfleet may take
     Microtransit to the Welland Terminal."* **This is the evidence the small municipalities need,
     from the operator, not from St. Catharines.** PASS.
  4. *In-population* — general public transit, no disability eligibility. It ships as **the remedy
     for the specialized-transit in-town exclusion**, which is a real navigation fact, not as a
     disability programme. PASS on that framing.
  5. *Contact* — 1-833-678-5463; **the operator publishes an extension the finder did not have:
     *"You can also book by calling 1-833-678-5463 ext. 1."*** Grimsby Town Hall accessibility line
     905-945-9634. PASS.
  6. *Currency* — `nrtransit.ca` carries a **31 July 2026** news item and an operational notice
     dated **24 April 2026**. Strong. PASS.
- **What moved:**
  - ⭐⭐ **The domain move.** `niagararegion.ca/transit/*` no longer serves transit content — it
    301s to `nrtransit.ca`. This is a repoint that affects any Niagara transit row, not just this
    one.
  - ⭐⭐ **The Grimsby page carries, verbatim, the specialized-transit exclusion that is the whole
    reason this row exists — and the finder paraphrased it rather than quoting it:** *"Please note
    that Specialized Transit **cannot travel within Grimsby**, but can transit to and from the
    other 11 municipalities."* Carry those words.
  - ⭐ **Operational rules the register row does not carry, all from `nrtransit.ca/microtransit/`:**
    *"Cancel at least 4 hours before your pickup time. Repeated late cancellations or no-shows may
    result in temporary booking limits."* · *"15-Minute Pick-up Window: Your designated driver will
    arrive within a 15-minute pick-up window."* · the $3.50 fare *"covers unlimited transfers for
    two hours from when you first pay"* — the finder had the fare but not what it buys.
  - ⭐ **A live service defect, dated 24 April 2026, that a family will hit:** *"Fort Erie and
    Niagara Falls users: We are experiencing a service issue affecting multimodal journeys. The app
    only shows the microtransit portion of your trip; bus legs are not displayed. You must plan
    your own bus travel to/from a hub and allow extra time."*
  - **Zones are published only as an interactive map** — there is no text list of zone boundaries.
    Recorded as a gap, not guessed.
  - ⚠ **Two stale-adjacent items on the Grimsby page, flagged not smoothed:** it describes Red
    Cross transportation as a partnership with the *"Hamilton Niagara Haldimand Brant **LHIN**"* — a
    body that no longer exists under that name (Ontario Health atHome); and it gives CSSN's age gate
    as **"seniors 60 years of age or older"** where CSSN's own site says **65+** (see N114).
  - **A separate shippable item surfaced on the accessibility page: the Support Person Pass** —
    *"provided to those riders who require an attendant… across the Niagara region. Applicants must
    apply for the pass and have a medical professional confirm the requirement for a support person.
    The support person rides for free and there is no charge for the pass."* Not in this batch;
    named here so it is not lost.
- **Catchment, per municipality:** NT+ serves **Grimsby · Lincoln · Pelham · Wainfleet · West
  Lincoln** (5 of 12) for intra- and inter-municipal travel, plus connections at the St. Catharines
  and Welland terminals and Port Colborne City Hall. It does **not** serve the other seven as an
  origin zone on this evidence. Do not write "Niagara-wide."
- **Dated facts:** The multimodal-app defect notice is dated **24 April 2026** and was still posted
  on 2026-08-22 — carry it as *"as of 22 August 2026 the operator still has a notice up, first
  posted 24 April 2026, that…"*, not as a permanent property.

---

### N048 NOTL Volunteer Talent Bank — Snow Shovelling Assistance
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Town of Niagara-on-the-Lake, municipal. PASS.
  2. *URLs* — parent `/recreation-events/volunteer-talent-bank` **200**; child (the request form)
     `/webform/shoveling_assistance` **200 via a 301 to `https://www.notl.com/form/shoveling-assistance`**
     — ⚠ **the finder recorded the pre-redirect path; carry the redirect target.** PASS.
  3. *Catchment* — Town of Niagara-on-the-Lake only, and the Town states the boundary itself:
     *"all volunteer opportunities must take place in, be associated with, or somehow serve
     Niagara-on-the-Lake."* PASS.
  4. *In-population* — ⚠ **no disability test and no age test — confirmed by reading the live form's
     own fields, which are exactly: First Name · Last Name · Address · Phone Number · Email
     Address.** Open to anyone who asks. The finder's most useful claim, independently reconfirmed.
     PASS.
  5. *Contact* — **905-468-3266 ext. 0** (staff will complete the form for you by phone),
     info@notl.com, 1593 Four Mile Creek Road, Virgil. PASS.
  6. *Currency* — ⭐ **the finder's stated weak point is now closed:** the page renders a live Town
     alert stamped *"Updated: Fri, 07/31/2026 - 15:22"*. That is a dated first-party artifact.
     PASS.
- **What moved:**
  - ⭐⭐ **The liability and no-guarantee clause, verbatim, which the register row body does not
    carry (it appears only in the finder's confidence note):** *"while Town Staff will do their
    best to match requests with willing volunteers, **assistance cannot be guaranteed**.
    Additionally, the Town of Niagara-on-the-Lake **is not liable for any actions, omissions, or
    outcomes** related to the volunteer snow shovelling program."* A caregiver arranging winter
    cover for a relative must be told this is best-effort matching, not a service.
  - ⭐⭐ **What actually gets cleared, and it is the opposite of St. Catharines':** the Town's own
    volunteer-recruitment copy says *"Whether it's **clearing driveways or walkways** during or
    after a snowfall."* St. Catharines (N023) clears the **City sidewalk only** and explicitly not
    the driveway or the windrow. NOTL's volunteers do the driveway. Neither row said this against
    the other; the contrast is the caregiver-useful fact.
  - **The matching mechanism, which sets expectations:** the Town emails its registered volunteer
    list; *"a willing volunteer will contact you directly to arrange assistance."* No one is
    dispatched.
  - Nothing refuted. Three entry points (`/snow`, `/accessibility`, the Talent Bank page) and the
    phone-assisted form-filling route both stand.
- **Catchment, per municipality:** Niagara-on-the-Lake **only** (1 of 12).
- **Dated facts:** none with an expiry. The 31 July 2026 alert is a flooding notice, not a
  programme date — use it as currency evidence, not as programme content. "Winter" recurs annually;
  phrase as *"the Town runs this each winter"*, with the no-guarantee clause attached.

---

### N055 Niagara Centre for Independent Living (NCIL)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — real and multiply witnessed across **three independent backends**: (a) the org's own
     domains `ncil.ca` **200, 29,249 B** and `abilityforlife.ca` **200, 136,801 B** (whose `<title>`
     is *"Home | Niagara Centre For Independent Living | Ontario"* — same body, second domain, not a
     namesake); (b) `hnhbhealthline.ca` node **182826** (6-digit id = healthline family) **200**;
     (c) **`dfontario.ca`**, the provincial Direct Funding program's own contact register run by the
     Centre for Independent Living in Toronto — `contact/niagara.html` **200, 6,490 B**. Also an
     accredited member of Independent Living Canada. PASS.
  2. *URLs* — all five typed URLs fetched individually, all 200. Plus `ncil.ca/wp-json/wp/v2/pages`
     **200, 37,042 B, 4 pages**. PASS.
  3. *Catchment* — see the correction below; the org serves **all twelve Niagara municipalities**
     for its Niagara programmes (*"individuals who live with a disability, living in the Niagara
     Region"*, *"throughout Niagara"*, and *"We can meet you in our main office in St. Catharines
     **or at a location suitable to you within the Niagara Region**"*), and its **Direct Funding
     limb reaches beyond Niagara**. PASS.
  4. *In-population* — cross-disability. `dfontario.ca` states it plainly: *"The Niagara Centre for
     Independent Living is **Niagara's only cross-disability organization**… we support any person
     with any disability."* NCIL's own About page names *"adults with developmental disabilities"*;
     the Direct Funding limb is physical-disability-only (below). PASS.
  5. *Contact* — 122 Queenston St, St. Catharines L2R 2Z3 · 905-684-7111 · TTY 905-684-0420 · Fax
     905-684-1199. **Address, phone, TTY and fax are identical on `ncil.ca` and on `dfontario.ca` —
     two backends agree.** PASS.
  6. *Currency* — ⚠ **weaker than the finder recorded, and this is the correction that matters
     most.** See below. PASS but thin on the service detail.
- **What moved:**
  - ⭐⭐ **The Direct Funding catchment is WRONG in the register and I have both sides.** Register/
    healthline: *"Niagara and Brantford Areas."* NCIL's own services page: *"Niagara Centre for
    Independent Living provides information and support to Self-Managers in **Niagara, Brant,
    Haldimand and Norfolk**."* `dfontario.ca/contact/niagara.html`: *"**Covers the regions of Brant,
    Haldimand-Norfolk and Niagara**."* Two independent backends agree it is **Brant (the county) +
    Haldimand-Norfolk + Niagara** — not "Brantford", and Haldimand-Norfolk is missing from the
    register entirely.
  - ⭐⭐ **The named Direct Funding facilitator in the register is not what the provincial register
    publishes, and the role is currently being recruited — do not ship a person.** Register:
    *"DF facilitator **Anne Marie Covello-Baxter**, annemarie@abilityforlife.ca."* NCIL's own
    services page (last modified **2023-06-28**): *"call **Anne Marie** at 905-684-7111 x 231."*
    `dfontario.ca` (the program's own register): *"**Evelean Nakitende**, Direct Funding Community
    Facilitator, Tel: (905) 684-7111 Ext: 231."* And NCIL's About page carries a **live job posting
    for "Direct Funding Community Facilitator(s) — TWO positions."* Carry **the extension (x 231)**,
    not a name or a personal email.
  - ⭐⭐ **The Direct Funding eligibility test the register does not carry, verbatim, four
    conditions — and the fourth is an exclusion that will surprise a caregiver:** *"You can apply
    for Direct Funding if: You are **16 or over** · You are a **resident of Ontario, with a valid
    Ontario Health Card** · You require attendant services due to a **permanent physical
    disability** · **You can direct your own care**."* The register carried only "16 and over" and
    "People with physical disabilities". *"You can direct your own care"* rules out a large part of
    this project's population, and a family must be told before they apply.
  - ⭐ **NCIL does not administer Direct Funding — it supports it.** Verbatim: *"This innovative
    program is funded by the Ministry of Health and Long Term Care and **administered by the Centre
    for Independent Living in Toronto**."* CILT's own line, from `dfontario.ca`: **1-800-354-9950**.
    The register reads as though NCIL "runs" it.
  - ⭐ **Direct Funding is portable:** *"You receive monthly funds to pay your attendants and **the
    program is portable throughout Ontario**."*
  - ⭐ **CURRENCY IS WEAKER THAN CLAIMED.** `ncil.ca`'s WordPress `modified` dates are: `home`
    **2025-06-19**, `who-we-are` **2025-11-07**, `services-support` **2023-06-28**, `contact-us`
    **2023-06-28**. Every service fact on this row — the programme list, the extensions, the
    advocacy catalogue — comes off a page **untouched since June 2023**. The finder's currency
    evidence (the job posting, "35 Years") sits on `who-we-are`, a different page. The healthline
    record's *"last completely updated on February 17, 2026"* is the only 2026 witness, and a
    registry is strong for existence and **weak for currency**. Ship, but ship the extensions as
    "published by NCIL" and expect drift.
  - ⚠ **Three different accreditation counts across three live pages** — `ncil.ca` "one of **24**
    centres", `abilityforlife.ca` "one of **25**", `dfontario.ca` "one of **27**", and
    `dfontario.ca` still says *"In 2013 we will celebrate 25 years"*. Do not carry a centre count.
  - ⚠ **`dfontario.ca/contact/niagara.html` is itself a stale page** (the 2013 line). It is still
    good evidence for the address block and the catchment, which agree with the org's own site; it
    is not evidence of current staffing.
  - **Hamilton-shared-systems check:** NCIL's **Community Participation / Peer Supports** limb
    *"accepts referrals through Developmental Services Ontario"* (i.e. DSOHNR, already carried as
    `loc_dsohnr`, `serves_municipalities` already includes Niagara). **No Niagara-local DSO door is
    being authored here** — NCIL is a service DSO refers *to*. Correct as filed.
- **Catchment, per municipality:** NCIL's Niagara programmes: **all twelve** — evidenced by
  *"throughout Niagara Region"* plus the outreach clause *"at a location suitable to you within the
  Niagara Region"*, which is the only line in this batch that positively answers the drive-40-
  minutes problem for Wainfleet/West Lincoln/Pelham. Direct Funding: **Niagara + Brant +
  Haldimand-Norfolk**, from two backends.
- **Dated facts:** none with an expiry. The healthline node's *"last completely updated on February
  17, 2026"* is a registry timestamp, not a programme date.

---

### N201 NCIL Advocacy Services (Niagara Centre for Independent Living)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** Entity/contact/catchment as N055 (same body, three backends) — PASS. *URLs* —
  `ncil.ca/wp-json/wp/v2/pages?per_page=100` **200, 37,042 B**, and it is genuinely only four
  pages, exactly as the finder said. *In-population* — the advocacy catalogue is disability-gated:
  *"individuals who live with a disability, living in the Niagara Region."* PASS.
  *Currency* — ⚠ see N055: **the advocacy detail lives on `services-support`, `modified`
  2023-06-28.** The finder's job-posting artifact is on a different page. PASS but thin.
- **What moved:**
  - **The two ⭐ verbatim blocks the finder quoted read back EXACTLY off the live `wp-json` body** —
    *"Financial stability — Assistance with ODSP applications, discretionary benefits, CPP
    disability applications, LTD applications, Veteran's Affairs Canada, disability tax credit,
    RDSPs and related advocacy"* and the Transportation/Mobility block naming Niagara Specialized
    Transit, paratransit, **service dogs**, ADP, OMOD and home modification. Nothing refuted. This
    is the one row in the batch where the finder's headline quotes needed no correction.
  - ⭐ **Four more advocacy sub-headings the register row drops, and two of them are the reason a
    caregiver would call:** *"Individual Advocacy — …assistance with obtaining & navigating health
    care/community care systems, **short term counselling** & referral"* · *"Community Connection —
    Refer and connect to community services… refer to most appropriate service provider for
    housing, crisis services **with 'warm transfers' whenever possible**"* · *"Pre-employment
    Services… education connection for completion of high school"* · *"**Housing services** —
    …**referrals to Niagara Renovates Program**, and educate individuals, builders/landlords."*
    That last one links this row directly to **N140** in this same batch.
  - ⭐ **Ext. 222 is shared, not advocacy-only.** The live page publishes *"call 905-684-7111 x 222"*
    for **Work Link Employment Services** as well as for Advocacy. The register presents 222 as the
    advocacy line. Both are true; say so, or a family expecting an advocate gets employment intake.
  - ⚠ **The employment limb is an Employment Ontario–adjacent service and needs the Hamilton check.**
    Work Link is *"funded in part by the Government of Canada and the Government of Ontario"* and
    NCIL is not Fedcap. `grep -i fedcap data/` → 1 hit in `local_resources.csv`, 0 in `programs.csv`
    — the carried Fedcap body is the Employment Ontario service-system manager for
    "Hamilton-Niagara". **Work Link is a provider, not the EO door; filing it as a provider is
    correct, and no Niagara-local EO door is authored.**
  - Confirmed and worth carrying: **the advocacy line is not DSO-gated** while **Community
    Participation (ext. 225) explicitly is** — *"This program accepts referrals through
    Developmental Services Ontario."* The finder's point stands on the source's own words.
- **Catchment, per municipality:** all twelve, with the outreach clause *"or at a location suitable
  to you within the Niagara Region"* — the only positively-evidenced home-visiting reach in this
  batch. Direct Funding limb: Niagara + Brant + Haldimand-Norfolk (not "Brantford").
- **Dated facts:** none.

---

### N104 NCIL Advocacy Services
- **VERDICT:** REJECT — **duplicate of N201**, not a refutation of the service.
- **Six tests:** not re-run; this is the same programme, same body, same phone, same quoted
  outreach sentence (*"We can meet you in our main office in St. Catharines or at a location
  suitable to you within the Niagara Region"* — which also appears verbatim inside N201's source
  page). The register row carries only a `contact` field and a provenance heading.
- **What moved:** the register's own caution about the extractor's error bars applies here. **N104
  and N201 are the same candidate surfaced from two finder files** (`06_snowball_subB_health.md ::
  (b1)` and `15_pass2_thin_axes.md`). Fold N104's one distinct contribution — the meeting-place
  sentence — into **N201**, which is the fuller row, and drop N104 so the merge does not author two
  advocacy rows for one programme. **Rejected as a duplicate, not as a service: the service is
  real and ships under N201.**
- **Catchment, per municipality:** as N201.
- **Dated facts:** none.
- **If REJECT:** the evidence is the identity of the target — same organisation (`ncil.ca`), same
  programme name, same extension (905-684-7111 x 222), and N104's quoted sentence is present in
  N201's own source body.

---

### N076 Weekend Respite Services (Inclusion West Niagara)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Inclusion West Niagara; own domain **200, 53,121 B**, WordPress REST index served
     with per-page `modified` dates. A former Community Living affiliate, 60+ years old by its own
     account. PASS.
  2. *URLs* — the rendered page is JS-only exactly as the finder said; `wp-json/wp/v2/pages`
     **200** with the full content. `?slug=children` **200**, `modified` **2026-04-19T14:04:16** —
     the finder's date confirmed to the minute. `?slug=about` **200**, `modified` **2026-04-24**.
     PASS.
  3. *Catchment* — ⭐ **the finder inferred west Niagara from two building addresses; I found the
     agency stating it, first-party, on its About page:** *"For more than 60 years, we have worked
     alongside individuals and families **across Grimsby, Lincoln, and West Lincoln**."* The
     inference is now evidence. PASS.
  4. *In-population* — the Children's Services framing sentence is *"We support **children with
     developmental disabilities** and their families."* ⚠ The Weekend Respite paragraph itself does
     **not** repeat the disability wording — it says *"planned, centre-based support for children
     and youth in a safe, welcoming environment."* The disability gate is inherited from the page,
     and the referral gate (Contact Niagara) is a developmental-services intake. PASS, on the page,
     not on the paragraph.
  5. *Contact* — Respite Program **905-563-4115 ext. 116**. PASS.
  6. *Currency* — `modified` 2026-04-19 on the programme page, 2026-08-10 on the board page. PASS.
- **What moved:**
  - ⭐⭐ **Catchment upgraded from inference to a first-party sentence** (above) — and it lands on
    **three of the five small municipalities the brief flags**: Grimsby, Lincoln, West Lincoln.
  - ⭐⭐ **Contact Niagara publishes TWO different numbers on this one page and the register carries
    only one.** Children's Services application: *"Contact Niagara **1-905-684-3407**."* Respite and
    Summer Camp Inclusion referral: *"They can be reached at **1-800-933-3617**."* Both verbatim,
    both on `inclusionwestniagara.ca/services-supports/children/`. Carry both.
  - ⚠⚠ **`grep -i "Contact Niagara" data/local_resources.csv data/programs.csv` → 0 / 0. Contact
    Niagara is the referral gate for children's developmental services in Niagara and Layer 1 does
    not carry it at all.** It is *not* one of the five Hamilton-shared systems (DSOHNR is the
    **adult** door, from 16/18; Contact Niagara is the children's door and is Niagara-specific), so
    this is a genuine missing spine row, not a duplicate. Flagged for the orchestrator — it is
    referenced by N076 and N154 in this batch alone.
  - ⭐ **Three sibling programmes on the same page that no row in this batch carries**, all with
    live phone extensions: **Children's Supported Living** (*"a safe, home-based setting for **up to
    six male youth**"*, **1:2 staffing ratio**, awake + sleeping overnight staff, *"FASD, Autism
    Spectrum Disorder, Dual Diagnosis, and Acquired Brain Injury"*) · **Family Support Services**
    (ext. **113**, including *"Transitional Aged Youth (TAY) planning **beginning at age 14**"*) ·
    **Summer Camp Inclusion Program** (ext. **113**, *"dedicated inclusion workers for children
    attending local community camps"*, and the caveat *"**Availability is limited and depends on
    registration numbers and staffing resources**"*).
  - **The finder's cost field said "none published"** — correct; I re-read the page and there is no
    fee statement for respite. Ship as *"no fee published"*, not as "free".
- **Catchment, per municipality:** **Grimsby · Lincoln · West Lincoln** (3 of 12), stated by the
  agency. The two centres are in **Beamsville (Lincoln)** and **Grimsby**; West Lincoln families
  travel. Do **not** extend to the other nine on the strength of the Contact Niagara referral route
  — Contact Niagara is region-wide, the *service* is not.
- **Dated facts:** none with an expiry.

---

### N091 Brain Injury Association of Niagara (BIAN)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — own domain `bianiagara.org` **200, 204,977 B**, plus **CRA Charitable Registration
     No. 118954833 RR0001** printed on the site, plus the funder-side OTF grants register. Two
     backends, one of them governmental. ⚠ **The two look-alike domains the finder flagged are both
     confirmed traps:** `biana.ca` is a different org, and `braininjuryniagara.ca` 200s but
     redirects to an unrelated business. PASS.
  2. *URLs* — home **200**; `/oasis-clubhouse` **200, 191,450 B**; `/support-groups` **200**;
     **`/about-us` is a genuine 404** — I fetched it on its own and got a **2,207-byte,
     `noindex`, "404 Error: Page Not Found"** body, i.e. a real 404 and not a chrome-404. The
     finder's report is confirmed: their own nav links a dead page. PASS.
  3. *Catchment* — see below; **the register's "two groups in St. Catharines" is not supported.**
  4. *In-population* — *"a community centre **for people living with brain injury**"*, adults.
     Acquired brain injury is in scope. PASS.
  5. *Contact* — 905-646-2426 · info@bianiagara.org · 300 Bunting Road, Unit 4, St. Catharines
     L2M 7X3. ⚠ **The typo is still live:** `/support-groups` prints Rachel Irvine's address as
     **`rachel@bianiagra.org`** (missing the second "a"). Confirmed on the live page 2026-08-22 —
     do **not** carry it. PASS on the main line and on Tamara's `tamara@bianiagara.org` ext 1.
  6. *Currency* — **strong**: a future-dated event on the home page, *"Sat, Oct 17 · Oct 17, 2026,
     7:00 a.m. – 12:00 p.m., White Meadows Farm, 2519 Effingham St, Pelham, ON L2R 6P7"*. PASS.
- **What moved:**
  - ⭐⭐ **The register's catchment line is wrong in a way that would misdirect a family. It says
    "Clubhouse and two groups in St. Catharines." The live `/support-groups` page publishes a
    `Where:` for only TWO of the four groups**, and neither is in St. Catharines:
    - *Welland Friends Helping Friends* — **Welland Public Library, 50 The Boardwalk, Welland**;
    - *West Niagara Peer Support* — **Grimsby Public Library, 18 Carnegie Lane, Grimsby**.
    The **Men's** and **Women's** Peer Support Groups publish **`Who:` and `When:` but no `Where:`
    at all.** Their location is *unpublished*, not St. Catharines. Ship the two known venues and
    record the other two as location-unknown — ask on the phone.
  - ⭐⭐ **All four meeting schedules, which the register does not carry at all:** Men's — *"Second
    Thursday of every month from 1:00 PM to 2:00 PM"* · Women's — *"Last Thursday of every month
    from 1:00 PM to 2:00 PM"* · Welland — *"First Friday of every month from 1:00 PM to 2:00 PM"* ·
    West Niagara — *"Third Wednesday of every month from 6:00 PM to 7:00 PM"*. Only the last is an
    evening group; the other three are early-afternoon, which decides whether a working caregiver
    can attend.
  - ⭐ **Clubhouse operating days, verbatim and not in the register:** *"The Oasis Clubhouse is a
    community centre for people living with brain injury, **which operates Monday to Thursday**."*
  - **The two exclusions the finder called the most important lines read back verbatim, unaltered**
    — *"we are unable to offer one-on-one support… All members and visitors must be fully
    independent in their own care to attend independently. Should additional support be required,
    it must be arranged in advance"* and *"we kindly ask that you refrain from dropping in without a
    scheduled tour or intake, unless our Monthly Calendar indicates that it is a designated
    'drop-in' day."* Nothing refuted.
  - **Membership fee is still unpublished** after reading all three live pages. Ship as
    *"membership-based; fee not published"*, and route it to the phone ledger.
  - ⚠ **The three-ABI-bodies warning stands and is load-bearing.** `grep -i "Brain Injury" data/`
    → 7 / 9 hits, of which the substantive carried body is `loc_hiro` (Head Injury Rehabilitation
    Ontario, Hamilton, *"reaches well be…"*). **BIAN is not HIRO, not BICR Niagara, and not the
    Brain Injury Association of Fort Erie.** Do not merge.
- **Catchment, per municipality:** **Welland** (Welland-only group, stated) · **Grimsby** venue
  serving *"West Niagara"* (i.e. Grimsby, Lincoln, West Lincoln by the local convention) ·
  **St. Catharines** (the Clubhouse, 300 Bunting Rd — membership only) · **Pelham** (the annual
  October event venue only, not a service). The Men's and Women's groups are stated as *"open to all
  … adults **in the Niagara region**"* but have **no published venue**, so they cannot be counted
  as reach for any municipality. Reaches **5 of 12** at most, and the reach for the seven others is
  the Clubhouse in St. Catharines — a drive.
- **Dated facts:** *"Kerry's Heads for the Hills, Oct 17, 2026, 7:00 a.m.–12:00 p.m., White Meadows
  Farm, 2519 Effingham St, Pelham"* — **has not happened yet** as of 2026-08-22. Phrase as *"runs
  17 October 2026"*, not "ran". The site's © 2023 footer is a stale copyright, not a closure.

---

### N114 CSSN Transportation ("Happy in my Home")
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Community Support Services of Niagara, trading as Happy in my Home. Own domain
     **200, 24,602 B**; healthline node 10321 (5-digit id = healthline family) in two region runs;
     and **a third, independent municipal witness I added: the Town of Grimsby's transportation
     page names CSSN by name.** PASS.
  2. *URLs* — `happyinmyhome.ca/services/transportation/` **200, 24,602 B** — byte-identical to the
     finder's read. PASS.
  3. *Catchment* — the extension list is published and it is the catchment; see below. PASS.
  4. *In-population* — ⭐ the both-directions test comes out **IN**, verbatim: *"prioritize rides to
     medical appointments for **older adults (65+) or adults living with a disability** living
     within the Niagara Region"*, and the direct question *"Are you an older adult (65+), **or an
     adult living with a disability**…"* Disability is an **alternative** to the age test, not a
     subset. PASS.
  5. *Contact* — 905-682-3800 + extension; three offices. PASS with one unresolved digit (below).
  6. *Currency* — the dated Niagara Community Foundation $7,500 acknowledgement is on the live page;
     `wp-json modified` 2026-07-15. PASS.
- **What moved:**
  - ⭐⭐ **A direct source conflict on CSSN's age gate that no one in this batch had, because it
    needs two sources: CSSN's own page says 65+, and the Town of Grimsby's own page says 60+.**
    Grimsby, verbatim: *"Community Support Services of Niagara (CSSN) is a non-profit agency that
    provides transportation services to **seniors 60 years of age or older**, or adults with
    disabilities."* CSSN, verbatim: *"**older adults (65+)** or adults living with a disability."*
    **The agency's own page governs — carry 65+** — but the disability route is unaffected either
    way, and that is the route this project uses.
  - ⭐ **The transportation programme is NOT medical-only, and the register's summary implies it
    is.** Verbatim: *"our Transportation program **also provides rides to non-medical appointments
    such as shopping, banking, etc.**"* — with medical *prioritised*, not exclusive. The finder's
    own `route`/`disability_hook` fields carry "medical or non-medical" but the row's summary does
    not.
  - **The Grimsby/Wainfleet extension gap is confirmed, not resolved.** The published list is
    exactly: *"ext. 709 St.Catharines/Thorold/Niagara Falls/NOTL/Fort Erie · ext. 753
    Lincoln/West Lincoln · ext. 773 Welland/Pelham/Port Colborne."* **Grimsby and Wainfleet appear
    nowhere.** That is 10 of 12 named. Do not smooth it to "all twelve": the eligibility prose says
    *"living within the Niagara Region"* while the operational routing names ten. → **phone ledger:
    which extension covers Grimsby and Wainfleet?**
  - **The Beamsville address conflict is unresolved and must not be flattened.** Agency's own page:
    *"Beamsville Office: **5046** Valleyview Rd."* Healthline: **5045** Valleyview Rd, Beamsville
    L3J 1W7. One digit apart, agency vs registry. → **phone ledger.**
  - **Cost remains unpublished** — *"Transportation fees vary based on distance; please contact us
    for details"*, plus *"you are responsible for any parking fees or tolls"* and *"billed monthly
    via Direct Debit."* The finder's own LOW-on-cost flag stands; ship thin, do not guess.
  - **Hamilton-shared check:** none of the five apply — CSSN is a charity provider, not a system
    door. `grep -ic "Community Support Services of Niagara" data/` → 0 / 0, confirmed. NEW.
- **Catchment, per municipality:** stated region-wide; **operationally routed for ten**:
  St. Catharines · Thorold · Niagara Falls · Niagara-on-the-Lake · Fort Erie (ext. 709) · Lincoln ·
  West Lincoln (ext. 753) · Welland · Pelham · Port Colborne (ext. 773). **Grimsby and Wainfleet
  are unrouted on this page** — and Wainfleet is exactly the town the brief says has no fallback.
  Offices in St. Catharines, Beamsville (Lincoln) and Welland.
- **Dated facts:** none with an expiry.

---

### N160 Family Mental Health Support Network of Niagara (FSN)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — three backends, and this is the strong part of the row: the org's own Squarespace
     site **200, 61,123 B**; **Niagara Health** (a public hospital corporation) names it on
     `/site/mental-health-community-partners` **200**; and a **CanadaHelps charity page**
     (`canadahelps.org/en/charities/family-mental-health-support-network-of-niagara/`) is linked
     from its own donate button — a registry witness. PASS.
  2. *URLs* — home **200**, `/contact` **200**, `/calendar` **200**, `/programs/...psychosis...`
     **200**; Niagara Health parent **200**. PASS.
  3. *Catchment* — *"Supporting Niagara's Families since 1996"*; Niagara Health: *"for **Niagara
     families**."* Programmes are on **Zoom**, so no municipality is excluded by travel — except
     the walking group, whose *"Locations change weekly"* across Niagara Region trails. PASS.
  4. *In-population* — caregiver-facing mental-health education; the ill relative is *"older
     teenager or adult"*. In scope as a **caregiver** support, which is this project's user. PASS.
  5. *Contact* — **(905) 894-6808** and `contact@familysupportniagara.com`, published on the org's
     **own** `/contact` page **and** on Niagara Health's directory. Two backends agree. ⭐ This is a
     correction in the row's favour: the register attributes the phone only to the Niagara Health
     directory; it is first-party too. PASS.
  6. *Currency* — ⚠ **the finder's headline currency artifact is misread, and I have the arithmetic.
     See below.** PASS on a different artifact, at lower strength.
- **What moved:**
  - ⭐⭐ **THE CURRENCY CLAIM IS WRONG AND IT POINTS THE WRONG WAY.** The finder wrote: *"'Starting
    **Wednesday, September 10th**' — a forward-dated **2026** session, the strongest currency
    artifact available."* **September 10 is a Wednesday in 2025 and a Thursday in 2026.** The
    internally consistent reading is **Wednesday 10 September 2025** — a session block roughly a
    year stale, not a forward-dated one. Do not ship a September session date.
  - ⭐⭐ **Two further staleness signals on the same page confirm it.** The Mindfulness & Meditation
    "Register" button points at **`mailchi.mp/familysupportniagara/mm-fall2021`** — a **Fall 2021**
    registration page, live on today's home page. And the same workshop block is headed
    *"**9-Week** Coping Skills Workshop"* while its own body says *"**Over seven weeks**"* — the
    org contradicts itself in adjacent lines.
  - ⭐⭐ **The real 2026 currency artifact, which nobody had:** the psychosis webinar's own programme
    page states *"Our sessions start on **Wednesday, July 8th, 2026**."* **8 July 2026 was a
    Wednesday** — internally consistent, and it proves the organisation was running programmes
    seven weeks ago. But it is **in the past**, so the home page's *"New Webinar! … Registration Now
    Open!"* banner is **stale as of 2026-08-22**. Ship the org; do not ship any published session
    date.
  - **Programme list, with the schedules the register omits:** *Mindfulness & Meditation Practice
    Group* — *"Every Monday at 7:00 PM on Zoom"* · *Weekly Nature Walking Group* — *"Saturdays at
    10:30 AM | Locations change weekly"* · the coping-skills workshop — Zoom · *Forest Bathing* —
    ⚠ **not currently open**, verbatim: *"Stay tuned for the registration link, coming soon."*
  - **Cost confirmed free from a second backend:** Niagara Health, verbatim — *"**All workshops are
    free. Registration is required.**"*
- **Catchment, per municipality:** functionally **all twelve** for the Zoom programmes — the only
  row in this batch that reaches Wainfleet, West Lincoln and Pelham without a drive, and that is
  the reason to carry it. The walking group's locations rotate and are not published in advance.
- **Dated facts:** ⚠ **This row has the batch's worst dated-fact hazard.** Write it as: *"the
  organisation was running programmes as recently as a series that began 8 July 2026; the session
  dates published on its home page are stale (one resolves to September 2025 and one registration
  link dates to Fall 2021) — call 905-894-6808 for the current schedule."* Never publish
  *"starting Wednesday, September 10th."*

---

### N184 Centre de santé communautaire Hamilton/Niagara — Welland site
- **VERDICT:** EDIT `loc_cschn_hamilton` (+ extend `prog_cschn_ergotherapie`) — **not a new
  organisation row**
- **Six tests:**
  1. *Entity* — designated public service agency under **O. Reg. 398/93, item 38**; own domain
     `www.cschn.ca` **200, 273,481 B**. Governmental designation + own domain. PASS.
  2. *URLs* — `https://www.cschn.ca/` **200**; `/contactez-nous/` **200, 179,088 B**. ⚠ **The
     finder's warning is confirmed and it matters for the carried row:** `https://cschn.ca/` (bare
     host) 301s to `www.cschn.ca`, and a non-following client gets a zero-byte body. **The carried
     rows `loc_cschn_hamilton` / `prog_cschn_ergotherapie` store the bare host
     (`https://cschn.ca/clinique-medicale/services-dergotherapie/`) — repoint to `www.`.** PASS.
  3. *Catchment* — organisation covers Hamilton **and** Niagara by its own name and its designation;
     the Niagara delivery point is **Welland**. See below. PASS.
  4. *In-population* — the disability limb is the occupational-therapy service (home safety and
     mobility assessment, funding help for canes/walkers/wheelchairs, cognitive assessment),
     already modelled as `prog_cschn_ergotherapie` for Hamilton, ages 18+. PASS.
  5. *Contact* — read off `/contactez-nous/` and **all of the register's Welland values are
     correct**: 810 rue East Main, Welland L3B 3Y4 · Tél 905-734-1141 · sans frais 1-866-885-5947 ·
     télécopieur confidentiel 905-734-1017. COPD clinic: 1 promenade Vanier, Welland L3B 1A1 ·
     905-714-9935. PASS.
  6. *Currency* — WordPress per-page `modified`: `contactez-nous` **2026-04-17**,
     `apercu-des-services` **2026-07-21**, the mental-health/addictions page **2026-08-21**.
     Strongest currency in the batch. PASS.
- **What moved:**
  - ⭐⭐ **This is an EDIT, not a new row, and the register says so correctly.** `grep -i cschn
    data/local_resources.csv data/programs.csv` → **2 / 1**: `loc_cschn_hamilton` and
    `prog_cschn_ergotherapie`, both with `serves_municipalities: Hamilton`. **Extend the catchment
    and add the Welland site; do not author a second CSCHN organisation.** Confirmed against the
    live data.
  - ⭐ **A correction I attempted and then REFUTED against the source — recording it so nobody
    re-makes it.** My first parse showed the Welland site open Monday–Thursday only, which would
    have made the register's *"Fri 8:30–16:30"* wrong. Re-reading the **raw HTML** rather than the
    de-duplicated text shows the Welland block is *"lundi et mercredi : 8:30 à 17:00 / mardi et
    jeudi : 8:30 à 20:00 / **vendredi : 8:30 à 16:30**"* — the register's hours are **right as
    written**. The apparent conflict was an artifact of my own text extraction collapsing an
    identical line that appears three times on the page.
  - ⭐ **The Hamilton site's hours are DIFFERENT from Welland's and neither row carries them:**
    Hamilton (1320 rue Barton Est, L8H 2W1) — *"lundi, mardi et mercredi : 8:30 à 17:00 · jeudi :
    8:30 à 20:00 · vendredi : 8:30 à 16:30"*, Tél **905-528-0163**, sans frais **1-866-437-7606**,
    télécopieur confidentiel **905-528-9001**. Welland has **two** evening days (Tue and Thu);
    Hamilton has one (Thu).
  - **New contact detail:** the Welland COPD clinic's fax is **905-714-1088**.
  - **Designation check against the addendum:** the Niagara site is in **Welland**, which **is** one
    of the two municipalities O. Reg. 272/25 designates. The agency designation is a separate
    instrument (O. Reg. 398/93 under the FLSA) and is agency-scoped, not area-scoped — so it holds
    regardless. **No "designated" claim is being made for any other Niagara municipality.**
  - ⚠ **Do not read "serves all twelve" off the organisation's name.** The delivery point is
    Welland; a Grimsby or Fort Erie francophone family drives to Welland (or to Hamilton). The
    Region-wide claim is a *service-area* claim, not a *site* claim, and the row must say which.
- **Catchment, per municipality:** service **sites in Welland only** (2 addresses). Service *area*
  Hamilton + Niagara. The ON y va (EarlyON) note on the org's own page — *"Nous avons un site ON y
  va dans la région du Niagara et deux sites pour la région de Hamilton"* — confirms a single
  Niagara site. **1 of 12 as a place you can walk into; 12 of 12 as a catchment.** Both must ship.
- **Dated facts:** none with an expiry.

---

### N192 Infant Hearing Program — Language Services (Niagara Children's Centre, under ASCY)
- **VERDICT:** EDIT `prog_central_south_infant_hearing` — **not a new program row**
- **Six tests:**
  1. *Entity* — Niagara Children's Centre (a children's treatment centre) delivering for **ASCY**,
     the MCCSS-funded lead agency, which Layer 1 already carries as `loc_ascy`. PASS.
  2. *URLs* — `niagarachildrenscentre.com/infant-hearing-program` **200, 28,212 B**. PASS.
  3. *Catchment* — verbatim: *"IHP Language services are provided for children in the **Niagara
     Region**"*; and the lead-agency sentence — *"the lead agency… is **Affiliated Services for
     Children and Youth (ASCY)**, based in Hamilton, and **services the communities of Niagara,
     Brant, Haldimand-Norfolk and Hamilton**."* PASS.
  4. *In-population* — permanent hearing loss identified through universal newborn screening.
     Sensory disability, 0 to school entry. PASS.
  5. *Contact* — Niagara Children's Centre 905-688-3550 / 905-688-1890 ext. 110. PASS.
  6. *Currency* — live page naming the current partnership; the programme launched 2002 and the
     page describes present-tense delivery. PASS.
- **What moved:**
  - ⭐⭐ **The carried row's catchment field is wrong and I have both sides.** `prog_central_south_infant_hearing`
    carries `serves_municipalities: **Hamilton**`, while its own `notes` field already quotes the
    correct catchment (*"serves the Brant, Haldimand-Norfolk, Hamilton and Niagara communities"*)
    and its `plain_language_summary` says *"for Hamilton, Niagara, Brant and Haldimand-Norfolk."*
    **The prose is right and the structured field is wrong.** Extend `serves_municipalities` to
    include Niagara. Same for `loc_ascy` (`serves_municipalities: Hamilton`).
  - ⭐⭐ **The most useful new fact for a Niagara family, and no row in Layer 1 states it: the
    programme is SPLIT ACROSS TWO CITIES.** Diagnostic **audiology** is *"provided by a trained
    audiologist"* through the *"designated Infant Hearing Program audiologists"* — Layer 1 already
    carries that as `prog_hhs_audiology_clinic` (Ron Joyce Children's Health Centre, **Hamilton**,
    *"the regional diagnostic centre for the Infant Hearing Program"*). **Language services** are
    delivered locally at Niagara Children's Centre. A Niagara baby's family drives to Hamilton for
    audiology and stays in Niagara for speech-language. That is the navigation fact.
  - ⭐ **A likely age-gate defect on the carried row.** `prog_central_south_infant_hearing` carries
    `age_max: 5`. The Niagara page's own edge case, verbatim: *"If a family chooses not to send
    their child to school once they are eligible for their first year of kindergarten, **limited
    services will be available until the child reaches second-year kindergarten age**"* — i.e.
    beyond 5 for that family. Flag rather than silently widen.
  - ⭐ **No self-referral, verbatim:** *"Referrals come to Niagara Children's Centre **directly from
    the Central South Infant Hearing Program**… If you have questions regarding your child's
    hearing, please speak to your family doctor."* Confirmed on the live page.
  - **Additional service content worth carrying:** *"speech-language pathologists will generally
    **monitor progress every 6 months**"* and attend *"regular communication plan development
    meetings"*; **auditory verbal therapy (AVT)** named; and the **"Hear On" learning videos** for
    families.
  - ⚠ **`grep -ic "Children's Centre" data/` → 1 / 1** — both hits are the Hamilton Ron Joyce
    Children's Health Centre, not Niagara Children's Centre. **Niagara Children's Centre — the
    region's children's treatment centre — is not carried at all.** It is the target of N147 and
    N193 in this batch. Flagged for the orchestrator as a spine gap.
- **Catchment, per municipality:** language services **all twelve** (*"children in the Niagara
  Region"*), delivered from the Niagara Children's Centre in St. Catharines. Audiology: **Hamilton**.
- **Dated facts:** none with an expiry.

---

### N207 Support Our Troops — National Child and Youth Disability Reimbursement Program
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Support Our Troops, the charitable arm of **CFMWS** (Canadian Forces Morale and
     Welfare Services), a federal Crown-adjacent body. PASS.
  2. *URLs* — ⚠ **the typed URL is a redirect and the finder recorded it as a direct 200.**
     `https://cfmws.ca/support-services/education/education-supports/national-child-and-youth-disability-reimbursement-program`
     returns **200, 28,437 B — but `url_effective` is
     `https://www.supportourtroops.ca/Get-Support/Special-Needs-Grant`.** Carry the
     `supportourtroops.ca` path as canonical; the `cfmws.ca` one is a legacy alias. The finder's
     separate observation that the `/families/` variant 404s stands. PASS.
  3. *Catchment* — **national**, so all twelve Niagara municipalities equally — this is the one row
     in the batch where a "reaches everywhere" claim is structurally safe, because the gate is CAF
     membership, not geography. PASS.
  4. *In-population* — ⚠ **THE ELIGIBILITY GATE IS MISSING FROM THE REGISTER ROW ENTIRELY.**
     Verbatim: *"**Currently serving Regular and Reserve Force CAF members** with dependent
     school-aged children with disabilities who require accommodations to access their education.
     Dependent school-aged children must be **enrolled in an accredited elementary or secondary
     school or following a homeschool program.** Additional populations will be considered on a
     case-by-case basis."* The register presents this as available to "a military family" with no
     mention that **veterans and released members are not the named population**. PASS on the
     corrected framing only.
  5. *Contact* — ⭐ **the register says "via SWOMFRC / Support Our Troops", i.e. no contact at all.
     The page publishes one: `education@cfmws.com`.** PASS after correction.
  6. *Currency* — three dated FY2026-27 windows and a live programme-status line. PASS.
- **What moved:**
  - ⭐⭐ **The $2,500 is a CEILING made of two separate sub-caps, and a family that does not know
    this will apply wrong.** Verbatim: *"The program provides a **one-time reimbursement per
    category of support per child per fiscal year**: **Assessments/therapies, up to a maximum of
    $1,500**, not already covered by insurance; and/or **Equipment, up to a maximum of $1,000**,
    not already covered by insurance."* You cannot spend $2,500 on therapy. The register carried
    only the $2,500 total.
  - ⭐⭐ **The exclusion list, and it removes the two things a caregiver would most likely ask for:**
    *"Exclusions: **Camps, respite care, tutoring services**, life sustaining medical services,
    medical travel expenses"* and *"Warranties, repair/replacement packages, cellular devices,
    delivery/shipping fees, accessories (such as cases, screen protectors and equipment covers),
    life sustaining medical equipment/prescriptions."* Not in the register at all.
  - ⭐ **"not already covered by insurance"** — a coordination-of-benefits rule the register omits.
  - ⭐ **No pre-approval, verbatim:** *"There is **no pre-approval process**; all required validating
    documents and paid invoices must be submitted together in the Request for Reimbursement Form."*
    You pay first, then claim.
  - ⭐ **Documents required:** *"A current copy of the member's **Member Personnel Record Resume**"*
    plus professional validation plus paid receipts — and *"Support Our Troops will only provide
    reimbursement for disability-related expenses **validated by qualified professional**."*
  - ⭐ **Approval is not automatic:** *"Submitting the reimbursement request form **does not
    guarantee funding**… Non-eligible submissions will be notified of denial."*
  - ⭐ **You may split a claim across windows:** *"You may submit assessment/therapy receipts in one
    application window and equipment receipts in a different application window."*
  - **Window times are published to the hour, Eastern Time** — 06:00 open, 16:00 close.
  - **Hamilton-shared check:** not applicable — federal charity, no Ontario service system involved.
- **Catchment, per municipality:** national. All twelve Niagara municipalities, via SWOMFRC as the
  local family-resource centre. No municipality is excluded.
- **Dated facts:** ⚠ **three live windows and one has already passed.** Write it as: *"Window 1 ran
  15 June – 3 July 2026 and has closed. **The next window opens 15 October 2026 at 06:00 ET and
  closes 5 November 2026 at 16:00 ET**; a third runs 15 February – 5 March 2027. Receipts dated any
  time from 1 April 2026 are eligible in any of them."* The programme's own status line, live on
  2026-08-22, confirms the gap: *"The request for reimbursement form will be available here in the
  **next** application window."* Do **not** write "applications are open." Also carry the early-close
  risk verbatim: *"or until the maximum funding amount for the application window is reached,
  whichever comes first."*

---

### N115 De dwa da dehs nye>s Aboriginal Health Centre — Wheels for Seniors
- **VERDICT:** EDIT `prog_ddn_wheels_for_seniors` — **already carried; extend catchment, add the
  Niagara site, and fix one asserted fact**
- **Six tests:**
  1. *Entity* — Indigenous health centre; own domain **200, 29,192 B**; healthline node **180816**
     (6-digit id, healthline backend). Two backends. PASS.
  2. *URLs* — `aboriginalhealthcentre.com/wheels-for-seniors-medical-transportation/` **200**;
     healthline `listServices.aspx?id=10321&region=Niagara` **200** and the detail node **200**.
     PASS.
  3. *Catchment* — ⭐ **corroborated from the registry in the registry's own words:** node 180816
     gives **`Area Served: Hamilton Niagara Haldimand Brant`**, and the Niagara region listing files
     it under the heading *"These services are **located outside of Niagara, but provide service to
     Niagara**."* The agency's own mandate says the same. PASS.
  4. *In-population* — verbatim mandate: *"medical transportation to **Indigenous** Seniors (and
     those with early on-set aging), **as well as those with complex physical disabilities**."*
     Registry restates it as *"**Older Indigenous adults and adults with disabilities**."* The
     seniors title does not gate the disability stream — the both-directions test, measured on two
     backends. PASS.
  5. *Contact* — ⭐ **three site lines published in the site header that the carried row does not
     have:** *"Hamilton: 905-544-4320 · Brantford: 519-752-4340 · **Niagara: 289-438-1540**."*
     Niagara site: **145 Queenston St., St. Catharines, ON L2R 2Z9**. Registry adds fax
     905-544-4247, `info@dahac.ca`, and *"Hours: By appointment."* PASS.
  6. *Currency* — the agency page renders dated events for **Aug 24 and Aug 25, 2026** — i.e.
     **future-dated as of today, 2026-08-22**; footer © 2026. The registry record is older
     (*"last completely updated on October 15, 2025"*). Agency page is the stronger witness. PASS.
- **What moved:**
  - ⭐⭐ **ALREADY CARRIED — this must not become a new row.** `prog_ddn_wheels_for_seniors` exists
    with `serves_municipalities: **Hamilton**`, `last_verified_date: 2026-08-20`. The work is:
    extend the catchment to **Hamilton | Niagara | Haldimand | Norfolk | Brant** (the registry's own
    `Area Served`), and add the **St. Catharines site and its 289-438-1540 line** so a Niagara
    family is not sent to a Hamilton number.
  - ⭐⭐ **A fact asserted on the CARRIED row that I could not corroborate anywhere.** The carried
    row says: *"**Free** — and that is the contrast worth carrying, because the carried
    `prog_hamilton_ats_darts` charges a fare."* **The agency's own programme page states no fee at
    all**, and **healthline node 180816 has no `Fees:` field** (by contrast, the sibling record for
    the Canadian Cancer Society's Wheels of Hope on the same index *does* publish
    *"Fees: Annual registration fee for new patients 18 years and older"*, so the field is populated
    when a fee exists — a suggestive absence, not a proof). Downgrade to *"no fee published"* unless
    the original source can be named, and **do not ship a free-vs-paid comparison built on it.**
  - ⚠ **"HNHB LHIN" is stale naming on the agency's own page.** LHINs no longer exist; the same
    geography is now Ontario Health atHome HNHB, which Layer 1 carries as `loc_oh_athome_hnhb`
    (`serves_municipalities: Hamilton|Niagara|Haldimand|Norfolk|Brant|Burlington`). Carry the
    geography, not the defunct body's name.
  - ⚠ **Vehicle accessibility is NOT established.** The registry's *"Wheelchair Accessible —
    Elevator and lift"* describes the **building at 678 Main St E**, not the vehicles. A family
    with a wheelchair user must ask. → phone ledger.
  - **The capacity caveat is on both the agency page and the carried row, verbatim** — *"due to the
    volume of calls our service may not be able to accommodate all requests so consider what your
    other options may be"* — plus *"at least 48 hours notice"* and, from the registry,
    *"Call * pre-booking required."* Nothing refuted.
  - **Home-care shared-system check:** this is a transport programme, not home care; `loc_oh_athome_hnhb`
    already covers Niagara. No duplicate door authored.
- **Catchment, per municipality:** **all twelve**, by the registry's `Area Served` and the agency's
  mandate — but for **Indigenous** residents, and delivered from **Hamilton (678 Main St E)** and
  **St. Catharines (145 Queenston St.)**. Trips must be *within* the HNHB catchment.
- **Dated facts:** the site's Aug 24–25 2026 calendar entries are **in the future** as of 2026-08-22
  — use them as currency evidence, not as programme content.

---

### N034 Tax Deferral for Low-Income Seniors and Low-Income People with Disability (Lincoln counter)
- **VERDICT:** SHIP-WITH-CORRECTION — and this row plus **N126** and **N217** should be merged into
  **one regional programme row with a per-municipality counter list**, not three
- **Six tests:**
  1. *Entity* — Niagara Region (rules) + Town of Lincoln (counter). Both governmental. PASS.
  2. *URLs* — `lincoln.ca/PropertyTaxRelief` **200**. ⚠ **The Region link in the register row is a
     dead end and I found the live one.** `niagararegion.ca/government/budget-taxes/tax-relief.aspx`
     returns a **real 404** ("Page not Found - 404 Error"). The live regional page is
     **`https://www.niagararegion.ca/government/budget-taxes/default.aspx`** — **200** — and the
     application form is **`https://www.niagararegion.ca/government/budget-taxes/pdf/property-tax-deferral-senior-and-low-income-form.pdf`**
     — **200, 157,351 B, PDF 1.7, 4 pages, dated "July 2024"**. Neither was in the register row.
     PASS after repointing.
  3. *Catchment* — the **Region's** programme, so all twelve in principle; the counter is your own
     municipality. See N217 for the one that is missing from the form. PASS.
  4. *In-population* — verbatim: *"a person with disability and in receipt of **ongoing benefits
     under the Ontario Disability Support Program**"*, with **no age floor** on that stream. PASS.
  5. *Contact* — Lincoln: Tax Clerk, **905-563-2799**, and ⭐ **a tax-specific mailbox the register
     does not have — `propertytaxinquiries@lincoln.ca`** (the register has generic `info@lincoln.ca`).
     4800 South Service Rd, Beamsville L3J 1L3, Mon–Fri 8:30–4:30. PASS.
  6. *Currency* — Lincoln page © 2026, live alert stamped 11 Aug 2026; the Region's form is dated
     **July 2024**. PASS.
- **What moved:** — **this is the largest completion in the batch, and all of it comes from the
  Region's own application form, which nobody in the pool had opened.**
  - ⭐⭐ **A DEADLINE, verbatim: *"Deadline for submitting an application is **Feb. 28 of the
    following year** that the tax relief is being requested."*** Not in any pool row.
  - ⭐⭐ **IT IS A DEBT, AND THE FORM SAYS WHEN IT COMES DUE.** *"Repayment of the deferral amount
    will be due and payable to the Area Municipality on: **Transference of title of the property ·
    Disposition of property · Applicant ceases to be eligible for deferral of taxes**."* The third
    trigger is the one that matters: **stop receiving ODSP and the whole accumulated deferral falls
    due.** No pool row says this, and it is the difference between a benefit and a trap.
  - ⭐⭐ **A hard ceiling:** *"The accumulated amount of deferral **cannot exceed 50 per cent of the
    current assessed value** of the property."*
  - ⭐ **A one-year ownership qualifying period nobody carried:** *"The applicant must have owned a
    residential property **within the Niagara Region for a period of one or more years preceding
    the application**."* A family that just moved to Niagara does not qualify.
  - ⭐ **No interest:** *"In the event a tax deferral is granted, **no interest charges will be added
    to the amount deferred**."*
  - ⭐ **Annual re-application, twice stated:** *"application for deferral must be made on an annual
    basis"* / *"an application must be submitted to the local area municipality each taxation
    year."*
  - ⭐ **Arrears exclude you:** *"Tax deferral applies to **current taxes only** and not tax arrears
    or outstanding taxes"* and *"To maintain eligibility the **property taxes must be current**."*
  - ⭐ **The exact proof required, which decides whether a first attempt succeeds:** *"Ontario
    Disability Support Program (ODSP) — **T5007 slip or Notice of Qualification**"*, and — usefully —
    *"If an application for benefits is **pending approval or under appeal**, a photocopy of the
    completed application must be attached."* **You can apply while your ODSP claim is pending.**
  - ⭐ **Where it goes:** *"Application must be **addressed to the Municipal Treasurer** and submitted
    to the local area municipality in which the property is located."*
  - ⭐⭐ **A SECOND, GENUINELY DISABILITY-KEYED PROPERTY TAX PROGRAMME ON THE SAME TWO PAGES THAT NO
    POOL ROW NAMES.** Lincoln: *"**Exemption for Seniors and Persons with a Disability** — The
    Province of Ontario provides a property tax exemption for a portion of the assessed value of a
    residential property that was **built or modified to accommodate a senior or a person with a
    disability**, who would otherwise need to live in a facility where on-site care is provided."*
    The Region adds the number: *"**Ten per cent of the assessed value of new homes** built to
    accommodate seniors or persons with disabilities will also be exempt from property taxation"*,
    contact **1-866-296-6722** (MPAC). This is a direct accessibility-modification benefit and it
    is invisible in the pool. **Flagged for the orchestrator as a missing row.**
  - ⭐ **A third relevant programme:** *"**Compassionate Relief Due to Sickness or Extreme
    Poverty** — Property owners who are unable to pay property taxes due to sickness or extreme
    poverty can apply for a cancellation or reduction… Applications must be submitted by the
    property owner **directly to the Assessment Review Board (ARB)**… The deadline… is **February 28
    of the year after** the year for which the application is being made."* e-file at
    `tribunalsontario.ca/arb/e-file-an-appeal`, or `arb.registrar@ontario.ca`, or ARB, 15 Grosvenor
    Street, Ground Floor, Toronto M7A 2G6.
  - The register's headline verbatim quote and the navigation instruction both read back exactly.
    The finder's judgement that this is the best municipal tax-relief page of its six is correct.
- **Catchment, per municipality:** the deferral is **regional** — *"own your principal residence in
  **Niagara**"* — so eligibility reaches all twelve; the **counter is your own municipality's tax
  office**, and the Region's form prints the address of **eleven** of them (see N217).
- **Dated facts:** *"Deadline… is Feb. 28 of the following year that the tax relief is being
  requested"* — recurring, so for **2026 taxes the deadline is 28 February 2027**, which has **not**
  passed. Phrase it that way, never as "the deadline was February 28." The form itself is dated
  **July 2024** and is the current version linked from the live Region page.

---

### N126 Property Tax Deferrals for Homeowners (the regional programme, at the St. Catharines counter)
- **VERDICT:** SHIP-WITH-CORRECTION — **fold into the single regional row (see N034)** as the
  St. Catharines counter
- **Six tests:**
  1. *Entity* — City of St. Catharines administering the Niagara Region programme. PASS.
  2. *URLs* — `/community-services-and-supports/disability-assistance-programs/property-tax-deferrals-for-homeowners/`
     **200, 106,423 B**; the City's own form
     `stcatharines.ca/media/dewncytn/tax-deferral-application.pdf` **200, 33,401 B, application/pdf,
     4 pages**. Both live. PASS.
  3. *Catchment* — **St. Catharines residents only** at this counter; the *programme* is regional.
     PASS.
  4. *In-population* — verbatim: *"You are a low-income individual with disabilities receiving
     funding through the **Ontario Disability Support Program**"* (alternative: GIS). PASS.
  5. *Contact* — Financial Management Services, City Hall · **905.688.5600** · Fax 905.682.3631 ·
     **TTY 905.688.4TTY (4889)**. PASS.
  6. *Currency* — live page; the City's form is a local reprint of the Region's July 2024 form.
     PASS.
- **What moved:**
  - ⭐⭐ **Every substantive rule from N034 applies here and none of it is on this row**: the
    **28 February** deadline, the **50%-of-assessment cap**, the **one-year Niagara ownership**
    requirement, **no interest**, **annual re-application**, **arrears disqualify**, the **T5007 /
    Notice of Qualification** proof, the **pending-ODSP-application** allowance, and above all
    **the repayment triggers — transfer of title, disposition of the property, or ceasing to be
    eligible.** A St. Catharines family reading this row alone would not learn that leaving ODSP
    makes the whole deferral payable.
  - ⭐ **Two forms exist for one programme and they are not the same file.** The City serves its own
    `tax-deferral-application.pdf` (33,401 B) while the Region serves
    `property-tax-deferral-senior-and-low-income-form.pdf` (157,351 B, July 2024). A St. Catharines
    family should use the City's; do not send them to the Region's. Say which.
  - **The register's TTY observation stands** — the form letterhead's `905.688.4TTY (4889)` differs
    from the web pages' "type 711 for the operator", and both are published. Carry the TTY number:
    it is the more actionable of the two.
  - ⚠ **Duplication risk:** N034, N126 and N217 are three rows describing **one regional programme**
    from three municipal counters. Ship **one** programme row with a per-municipality counter list,
    or Layer 1 will carry three near-identical benefits.
- **Catchment, per municipality:** St. Catharines counter (P.O. Box 3012, St. Catharines L2R 7C2 on
  the Region's form). Programme: all twelve, minus the Thorold gap at N217.
- **Dated facts:** as N034 — 28 February of the following year, recurring; for 2026 taxes, **28
  February 2027**, not yet passed.

---

### N217 Thorold's property-tax pages say NOTHING about the regional deferral
- **VERDICT:** ABSENCE — **confirmed, and independently corroborated from a source stronger than
  the one the finder used**
- **Six tests:** an absence row; the applicable tests are the grain and the method.
  - *Method* — I did **not** re-run the finder's four passes over `thorold.ca`. I opened the
    **Niagara Region's own application form**
    (`niagararegion.ca/government/budget-taxes/pdf/property-tax-deferral-senior-and-low-income-form.pdf`,
    **200, 157,351 B, July 2024**) and read page 4, *"Area Municipal Addresses"*, in full.
  - *Result* — it lists **eleven** municipalities: City of Niagara Falls · City of Port Colborne ·
    City of St. Catharines · City of Welland · Town of Fort Erie · Town of Grimsby · Town of
    Lincoln · Town of Niagara-on-the-Lake · Town of Pelham · Township of Wainfleet · Township of
    West Lincoln. **The City of Thorold is not on it.**
- **What moved:**
  - ⭐⭐ **The finder recorded an absence of *publication by Thorold*. I can now state the stronger
    fact: the absence is on the REGION's own form too.** Two independent surfaces — the
    municipality's own site and the upper tier's application form — both omit Thorold. That is an
    absence at the grain the source covers, stated by a source, not a fetch-only "not found."
  - ⭐⭐ **This is not evidence Thorold families are ineligible — and the row must not imply it.**
    The Region's rule is *"own your principal residence in **Niagara**"* and *"submitted to the
    local area municipality **in which the property is located**"*; Thorold is a Niagara area
    municipality. The Region's *other* per-municipality table — the **Niagara Renovates MLS
    thresholds at N140** — **does** name Thorold, at $689,935. So the correct finding is: **the
    programme applies in Thorold, and neither the City nor the Region publishes where a Thorold
    family files it.** That is exactly the "no programme keyed to disability" vs "no help
    available" distinction the brief warns about, and getting it backwards would tell a Thorold
    family they cannot apply.
  - ⭐ **The remedy, and it is the whole value of the row:** carry Thorold's tax contacts explicitly,
    because they are not derivable from the Region's form — City of Thorold general line
    **905-227-6613**, `contact@thorold.ca`, and the tax mailbox `taxes@thorold.ca`. The form's own
    instruction — *"Application must be **addressed to the Municipal Treasurer**"* — is the missing
    routing step: a Thorold family addresses it to Thorold's Municipal Treasurer.
- **Catchment, per municipality:** the gap is **Thorold only** (1 of 12). The other eleven have a
  printed address on the Region's form.
- **Dated facts:** the form is dated **July 2024** and is the version the Region links today
  (2026-08-22). Phrase the absence as *"as of 22 August 2026, the Region's current (July 2024) form
  does not list Thorold"*, not as a permanent property.

---

### N045 Wainfleet property tax
- **VERDICT:** SHIP-THIN (as a routing/alias row) — **the Township's pointer is real but its target
  needed fixing**
- **Six tests:**
  1. *Entity* — Township of Wainfleet, municipal. PASS.
  2. *URLs* — `wainfleet.ca/taxes` **200, 23,637 B**. The only link the Township offers is
     `niagararegion.ca/government/budget-taxes/default.aspx?topnav=1` — **live, 200**, and it is in
     fact the correct destination (see N034: the `/tax-relief.aspx` path a reader might guess is a
     real 404). PASS.
  3. *Catchment* — Township of Wainfleet. PASS.
  4. *In-population* — the Township's own words name the population: *"tax rebates and deferral
     programs for seniors, low-income, **people with disabilities**…"* PASS as a pointer only.
  5. *Contact* — the Township publishes no tax-relief contact on this page. ⭐ **But the Region's
     form does, and it closes the gap: Township of Wainfleet, P.O. Box 40, Wainfleet, ON L0S 1V0**
     — Wainfleet **is** one of the eleven printed municipalities. PASS after completion.
  6. *Currency* — page live 2026-08-22. PASS.
- **What moved:**
  - ⭐ **The finder's "low on operational usefulness" is right about the Township's page and wrong
    about the family's situation.** The Township says nothing operational, but the **Region's form
    prints Wainfleet's filing address**, so a Wainfleet family is fully served — by the regional
    row, not by this page. Ship this as a **routing row that points at N034's programme**, and
    attach the deadline (28 Feb of the following year), the repayment triggers and the one-year
    ownership rule from there.
  - **Do not ship this as a standalone benefit.** It carries no eligibility, no amount and no route
    of its own.
  - ⚠ **The Township's own general line is 905-899-3463** (from the Wainfleet pages in this batch);
    the tax page itself gives no direct tax contact. → phone ledger, low priority.
- **Catchment, per municipality:** Wainfleet **only** (1 of 12) as a page; the programme it points
  at is regional.
- **Dated facts:** none of its own; inherits N034's 28 February recurring deadline.

---

### N036 Lincoln summer camp
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Town of Lincoln, Recreation. Municipal. PASS.
  2. *URLs* — parent `/parks-forestry-recreation-culture/program-registration/camp` **200**; child
     PDF `/sites/default/files/2026-05/2026 Summer Camp Parent Handbook.pdf` **200**, **6 pages**,
     path-dated `2026-05`. PASS.
  3. *Catchment* — Town of Lincoln, with a **non-resident** registration stream (two weeks later).
     Camp sites named in the handbook: **Fleming Centre**, **Jordan Arena** and a third ("Wing 3
     entrance"). PASS.
  4. *In-population* — see the correction below; the inclusion route is real. PASS.
  5. *Contact* — `recreation@lincoln.ca`; **extra-support line 905-563-2799 ext. 283** — which the
     handbook also gives as the **absence line**, so it is a real staffed number. PASS.
  6. *Currency* — handbook path `2026-05`; 2026 registration dates on the page; Town alert stamped
     **11 August 2026**. PASS.
- **What moved:**
  - ⭐⭐ **The finder attributed the inclusion prose to the camp page. It is NOT on the camp page —
    it is inside the handbook PDF.** I read the live `/camp` page end to end: it has no "special
    consideration" paragraph, no *"'special needs and considerations' include intellectual and
    physical disabilities"* sentence, and **no ext. 283**. All of that is in the **2026 Summer Camp
    Parent Handbook**, which the page links as *"View the Summer Camp Caregiver Handbook!"*. The
    quotes are accurate; the location is wrong, and the location is what decides whether a parent
    finds it. **A parent who reads the registration page and registers online will never see the
    extra-support line.** Store the handbook as the eligibility/contact source.
  - ⭐ **The published ratios stop at 12.** Handbook, verbatim: *"Leader to child ratios are **1:6
    for campers 4-6 years and 1:10 for 7-12 years**."* Camps run to **16**. **No ratio is published
    for 13–16** — recorded as a gap, not guessed.
  - ⭐ **Refund rule that will bite a family with a medically fragile child:** *"A refund will **not**
    be issued for individual sick days."* Plus *"If a camper becomes ill during the day we will
    contact the guardian to pick up the camper."*
  - **Water activities are part of camp** — *"Campers will be participating in water activities at
    either the Jordan Lions Pool or Spray Pad"* — which a parent of a child needing 1:1 water
    supervision needs before registering.
  - **Cost is still not published** — registration is priced inside PlayLincoln. Ship thin on cost.
  - ⚠ **The Town of Lincoln is in a State of Emergency**, alert stamped *"Updated: August 11, 2026 -
    8:37am… The Town remains in a State of Emergency due to recent flooding"*, still posted on
    2026-08-22 and on every Lincoln page in this batch. Not a programme fact, but it is the
    operating context for N034/N036/N037/N039 right now.
- **Catchment, per municipality:** Lincoln (1 of 12), residents first, non-residents admitted from
  a later date.
- **Dated facts:** ⚠ **the registration dates in the register row have already passed.**
  *"Lincoln Residents: Opens **March 30, 2026** at 6 p.m. (ages 4-6) / 7 p.m. (ages 7+);
  Non-Residents: **April 13, 2026**."* As of 2026-08-22, **summer 2026 registration is closed** and
  the summer is over. Phrase as *"registration for summer camp opened 30 March 2026 for residents
  and 13 April 2026 for non-residents; the Town also runs winter-break, March-break and PA-day
  camps, and waitlists are used"* — the waitlist clause (*"If there are enough waitlisted
  participants, additional camp spots may be added"*) is the part still live today.

---

### N037 Lincoln "Affordable Access"
- **VERDICT:** SHIP-WITH-CORRECTION — **and the correction is the most consequential in this batch**
- **Six tests:**
  1. *Entity* — Town of Lincoln page; the three programmes named are YMCA/Region, Canadian Tire
     Jumpstart and KidSport Ontario. PASS.
  2. *URLs* — `/events-our-community/grant-opportunities/affordable-access` **200**;
     `jumpstart.canadiantire.ca` **200, 192,273 B**; `kidsportcanada.ca/ontario/provincial-fund/`
     **200, 253,244 B**. ⚠ **`https://ymcaofniagara.org/programs/community-initiatives/prokids/`
     returns 200 — but it is a REDIRECT TO A PDF**: `url_effective` is
     `https://ymcaofniagara.org/wp-content/uploads/2023/04/S.03_17_Letter-to-Community-Partners_April-2023.r2.pdf`,
     **481,608 bytes, application/pdf**. A status check would have called this link healthy. PASS
     only because I followed the destination.
  3. *Catchment* — Lincoln page; the three funders are regional/national. PASS.
  4. *In-population* — income-tested child recreation funding, not disability-keyed. Ships as an
     affordability route. PASS on that framing.
  5. *Contact* — via each funder; the successor programme's line is below. PASS after correction.
  6. *Currency* — the Lincoln page is live and © 2026; **the ProKids text on it is three years and
     four months stale.** PASS on the page, FAIL on the content.
- **What moved:**
  - ⭐⭐⭐ **THE FINDER'S CALL IS CONFIRMED IN FULL, FROM THE REGION'S OWN LETTER, AND IT IS WORSE
    THAN "RENAMED".** The PDF that `…/prokids/` redirects to is a Niagara Region letter on Community
    Services letterhead, **dated April 21, 2023**, and it says, verbatim:
    *"Niagara Region is launching the **Niagara Kids Benefit**, a rebrand of the ProKids program
    formerly administered through the YMCA of Niagara… **Eligibility for the Niagara Kids Benefit is
    specific to Ontario Works recipients**"* · *"The YMCA will continue to process and serve
    applicants that applied to ProKids **up until April 21, 2023**"* · *"**Effective May 1, 2023**,
    families who are interested in applying for the Niagara Kids Benefit will need to apply by
    completing an application on-line through the **Discretionary Benefits Portal**… If the portal
    is not accessible, apply directly through the Ontario Works Discretionary Team by calling
    **905-641-9960 ext. 6072**."*
    **The programme did not just move — it narrowed from any low-income family to Ontario Works
    recipients only.** A disabled child's family on ODSP but not OW is outside it. Lincoln has been
    publishing the old, wider description for over three years.
  - ⭐ **The successor's route, which no pool row carries:** the **Ontario Works Discretionary
    Benefits Portal** at
    `https://www.niagararegion.ca/social-services/ontario-works/discretionary-benefits.aspx`, or
    **905-641-9960 ext. 6072** — the same extension the register's **N064** row calls "the rest of
    the silo's 6072". The two rows corroborate each other.
  - ⭐ **KidSport's amount, which the register row does not carry:** *"KidSport Ontario provides
    grants of **up to $250 per eligible child, per year (January 1st – December 31st)** towards
    sport registration fees"*, for children **18 or younger**.
  - ⭐ **Jumpstart's age band:** *"Financial assistance is available for children **ages 4-18
    years**."*
  - ⚠ **Discoverability, confirmed:** the page really does sit under *Events & Our Community →
    Grant Opportunities*, not under recreation or camps. A Lincoln parent looking for camp help will
    not find it, and that is worth carrying as a routing fact.
- **Catchment, per municipality:** the page is Lincoln's (1 of 12); **Niagara Kids Benefit is
  regional** (all twelve, OW recipients only); Jumpstart and KidSport are national/provincial.
- **Dated facts:** all in the past and must read as history, not as instructions: *"ProKids closed
  to new applicants on 21 April 2023 and was replaced on 1 May 2023 by the Niagara Kids Benefit,
  which is limited to Ontario Works recipients."* Never publish the ProKids description or the
  YMCA ProKids URL as a live route.

---

### N039 Lincoln Seniors' Club
- **VERDICT:** REJECT — **out of population**
- **Six tests:**
  1. *Entity* — Town of Lincoln, Recreation; `lincoln.ca/seniors` **200**. PASS.
  2. *URLs* — live. PASS.
  3. *Catchment* — Lincoln, at the Lincoln Community Centre, 4361 Central Avenue. PASS.
  4. *In-population* — ⛔ **FAIL, and it is the only test that matters here.** The published gate is
     *"Older adults **55+** and up"* and there is **no disability eligibility, no disability
     accommodation clause and no accessibility statement** on the page. It is a social and
     recreation club with a **$20 annual membership fee**. Under this project's inclusion rule —
     disability-specific or disability-relevant, income-based only with a disability hook — a
     general 55+ social club has **no hook at all**.
  5. *Contact* — 905-563-2799 ext. 441, recreation@lincoln.ca. PASS.
  6. *Currency* — live page. PASS.
- **What moved:** the finder scored this **medium** and gave no disability hook; the register row's
  `disability_hook` field is **empty**. Nothing about the row was wrong — it simply does not meet
  the inclusion rule. **Rejected on scope, not on evidence.**
- **Catchment, per municipality:** Lincoln only; irrelevant given the rejection.
- **Dated facts:** none.
- **If REJECT:** the evidence is the published eligibility — *"Older adults 55+ and up"* with a
  *"$20 membership fee"* — and the complete absence of any disability language on
  `https://www.lincoln.ca/seniors`. This is **not** a finding that Lincoln has nothing: N036's camp
  inclusion route and N034's tax page both ship.

---

### N044 Wainfleet Age-Friendly Advisory Committee
- **VERDICT:** REJECT as a Layer 1 row — **but its resource list is evidence that belongs on N114
  and N140, and that is a real gain**
- **Six tests:**
  1. *Entity* — Township of Wainfleet Council advisory committee. Real, municipal. PASS.
  2. *URLs* — `/town-hall/committees/age-friendly-advisory-committee` **200**. PASS.
  3. *Catchment* — Township of Wainfleet. PASS.
  4. *In-population* — ⛔ **FAIL.** The committee's own mandate is age and governance, verbatim:
     *"The Wainfleet Age-Friendly Advisory Committee **reports to Council, makes recommendations and
     promotes initiatives** in order for the Township to become a more age-friendly community."*
     It delivers **no service to any family**, and it has no disability eligibility because it has
     no eligibility at all. Six named volunteer members and a meeting schedule.
  5. *Contact* — 31940 Highway #3, PO Box 40, Wainfleet L0S 1V0 · 905-899-3463 · fax 905-899-2340 ·
     Mon–Fri 8:30–4:30. PASS.
  6. *Currency* — 2026 committee term, 2026 meeting schedule. PASS.
- **What moved:**
  - **The finder's own framing is the reason to reject:** the register's `disability_hook` reads
    *"indirect — the committee's mandate is age."* A committee that recommends to Council is not a
    programme, and shipping it would put a governance body in front of a caregiver.
  - ⭐⭐ **BUT its resource list is a genuine finding and it closes a gap I opened at N114.** The
    Township publishes, on its own page, a curated list of eleven outside resources — and two of
    them are rows in this very batch: **"Happy In My Home (Community Support Services of Niagara)"**
    and **"Niagara Renovates Program"**. At N114 I recorded that CSSN's published extension list
    names ten municipalities and **omits Wainfleet**. **The Township of Wainfleet's own website
    names CSSN as a resource for its residents.** That is a second, independent, municipal witness
    that Wainfleet is inside CSSN's service area even though CSSN's routing table does not print it.
    Move that evidence to **N114**.
  - The rest of the list, for the record: Hamilton Niagara Haldimand Brant Health Services ·
    McMaster Optimal Aging Portal · Ontario Health at Home · Niagara Seniors Services · Ministry for
    Seniors and Accessibility · A Guide to Programs and Services for Seniors · Ontario Tax Talk
    Webinars · Federal/Provincial Ministers Responsible for Seniors Forum · Programs and Services
    for Seniors. All seniors-framed; none disability-keyed.
- **Catchment, per municipality:** Wainfleet only (1 of 12).
- **Dated facts:** the Senior of the Year page carries a **closed** window — *"Nominations Closed —
  …open from February 1, 2026 – March 31, 2026"* — the Township states the closure itself, so no
  phrasing hazard. Not shippable content in any case.
- **If REJECT:** the evidence is the committee's own published mandate (advisory to Council) and the
  absence of any service, eligibility, or intake on the page. **This is not a finding that Wainfleet
  has nothing** — Wainfleet appears on the Region's tax-deferral form (N045/N217), is inside CSSN's
  area per this page, and is one of NT+'s five microtransit municipalities (N030).

---

### N046 Wainfleet Seniors Drop-in Centre
- **VERDICT:** REJECT — **out of population**
- **Six tests:**
  1. *Entity* — a volunteer seniors group using a Township facility; published on the Township site.
     PASS on existence.
  2. *URLs* — `wainfleet.ca/living-here/seniors` **200**. PASS.
  3. *Catchment* — Wainfleet; venue is the **Friendship Room at the Wainfleet Arena**. PASS.
  4. *In-population* — ⛔ **FAIL.** The register's own `disability_hook` field reads *"none;
     age-oriented"*, and the live page confirms it: exercise, euchre and dominoes for seniors, no
     disability language, no accessibility statement, no accommodation route. No hook.
  5. *Contact* — ⚠ a **private individual**: *"contact Kathy Emery at **905-414-8176** or by email @
     **akemery2000@gmail.com**"* — a personal mobile and a Gmail address. Even if the row shipped,
     publishing a volunteer's personal mobile in a product is a poor call, and the finder flagged
     the drift risk.
  6. *Currency* — live Township page. PASS.
- **What moved:** the content read back **exactly** as the finder recorded it, including
  *"refreshments are provided at no charge and no membership is required"* and *"Mondays and
  Wednesdays from 12:00 - 4:00 p.m."* **Nothing moved on the facts; the row fails on scope.**
- **Catchment, per municipality:** Wainfleet only.
- **Dated facts:** none.
- **If REJECT:** the evidence is the absence of any disability eligibility or accommodation on
  `https://www.wainfleet.ca/living-here/seniors`, plus the project's inclusion rule (a generic
  social programme is routing knowledge, not a row). Recorded, not lost: **Wainfleet has a free,
  no-membership drop-in twice a week** — if a Wainfleet row ever needs a "what is there locally"
  answer, this is it.

---

### N132 YMCA of Niagara — day camp subsidy, **and the Helping Hands programme behind it**
- **VERDICT:** SHIP-WITH-CORRECTION — **the disability programme is one click past the page the
  register describes, and it is the row that should ship**
- **Six tests:**
  1. *Entity* — YMCA of Niagara. ⭐ **Registry witness the register did not have: "YMCA of Niagara
     **Charitable Number: 11930 7064 RR0001**"**, printed in the site footer. Own domain + CRA
     registration. PASS.
  2. *URLs* — `/programs/day-camp/financial-assistance/` **200, 201,802 B**, content stamp
     **2026-04-01T08:54:42-04:00**; and the child the register only names in prose,
     `/programs/day-camp/helping-hands/` — **200**, content stamp **2026-04-01T09:16:59-04:00**. I
     fetched it; the finder did not. PASS.
  3. *Catchment* — YMCA of Niagara, based **#3-300 Bunting Rd, St. Catharines**, reached in the
     pool from the **Township of West Lincoln's** own day-camps page. Region-wide brand, multiple
     camp locations, none of them enumerated on these two pages. PASS, thin.
  4. *In-population* — ⭐ **the real hook is on Helping Hands, verbatim:** *"Our Helping Hands
     program offers **1:1 support for children with physical and/or, developmental disabilities,
     mental health or behavioural considerations**."* The financial-assistance page's hook is
     income, not disability. PASS on the child page.
  5. *Contact* — (905) 934-9755 ext. 280 (Day Camp office) and ⭐ **905-646-9622** in the site
     footer for #3-300 Bunting Rd — a second line the register does not have. ⚠ **Email addresses
     are obfuscated on both pages as `[email protected]`**, so there is no readable camp-office or
     Integration Team address; that is a gap, not a scrape failure. PASS.
  6. *Currency* — both pages stamped **1 April 2026**; the independent-PSW deadline names
     **June 1, 2026**. PASS.
- **What moved:**
  - ⭐⭐⭐ **HELPING HANDS HAS A PUBLISHED PRICE AND THE REGISTER ROW DOES NOT MENTION IT.**
    Verbatim: *"**The weekly fee for the campers in the Helping Hands program will be $360/week**,
    prorated for shorter weeks impacted by holidays."* The register row says the YMCA offers *"three
    separate ways to cut or cover YMCA day camp fees"*; the disability stream **costs $360 a week
    on top of that conversation**, and the YMCA says the fee is already *"less than the true cost of
    a one to one support program."*
  - ⭐⭐ **The age band is narrower than day camp's.** Helping Hands is *"**1:1 support for your child
    (ages 5-12 years)**"*. Day camp generally is wider. A 14-year-old with high support needs has no
    Helping Hands route.
  - ⭐⭐ **It is a WAITLIST, not an application, and the YMCA says so twice:** *"To express interest
    and to add yourself to the **Helping Hands waitlist**… **This does not guarantee you a spot**"*
    and *"we recognize that **we may not be able to meet the needs of every child**. **Limited
    spaces overall and a limited number of weeks are available**, and are subject to securing
    appropriate staff."*
  - ⭐⭐ **The order of operations, which will cost a family a season if they get it wrong:**
    *"Families who are applying for subsidy from the Niagara Region should **first complete the
    subsidy process for Helping Hands prior to contacting the YMCA**."* And on the parent page:
    *"If your child requires additional support in camp, **approval must be received from the
    Niagara Region**."*
  - ⭐⭐ **The bring-your-own-worker route, with a hard date — a direct Passport/SSAH use case:**
    *"If the YMCA is unable to support a camper in the Helping Hands program… **some families may be
    eligible to provide their own 1:1 independent personal support worker**… arranged for and **paid
    directly by the families**… **Arrangements… must be finalized and approved by the YMCA by
    June 1, 2026** in order for us to complete all necessary screening and training requirements."*
  - ⭐ **The published fit criteria**, which let a family self-assess: extra support required at
    school · extra support at home for *"basic care such as dressing and toileting"* · *"a
    disability exists that may affect their safety in our program"* · frequent breaks needed for
    self-regulation · *"**unable to remain in a group setting in a 1:12 ratio independently**"* —
    and that last line is also where the general camp ratio (**1:12**) is published.
  - ⭐ **The subsidy risk clause the register omits:** *"If your approval is not received, or it does
    not match the camps you have registered for, **payments will be processed as scheduled**."* The
    delayed-payment feature the register praises has a failure mode.
  - **Camp hours:** *"full day, Monday-Friday 8:30 a.m. – 4:30 p.m."*
  - The three funding routes (Region fee subsidy / Jumpstart with *"YMCA of Niagara (3-300 Bunting
    Road)"* as Organization Payee / Stronger Together) all read back correctly. Nothing refuted.
  - ⚠ **N037 cross-check:** the same YMCA runs the dead **ProKids** link. Do not treat "YMCA of
    Niagara administers children's recreation funding in Niagara" as current — ProKids left the
    YMCA on 1 May 2023.
- **Catchment, per municipality:** not enumerated on either page. The organisation is region-wide
  and the pool reached it from **West Lincoln's** own site, so at minimum West Lincoln families are
  directed here; the office is in **St. Catharines**. **Do not assert twelve-municipality camp
  locations** — none are listed. → gap.
- **Dated facts:** *"Arrangements for Independent Personal Support Workers must be finalized and
  approved by the YMCA by **June 1, 2026**"* — that date has **passed** as of 2026-08-22, and it is
  a **per-season** deadline. Phrase as *"for summer 2026 the independent-PSW deadline was 1 June
  2026; the YMCA sets one each season — ask for the current year's date"*, never as an open route.

---

### N167 Bridges Community Health Centre — Physiotherapy and Exercise
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Bridges Community Health Centre, an Ontario CHC. Own Wix domain **200, 128,502 B**;
     corroborated by **CASON's April-2026 partner directory** (a second, independent backend) with
     the same two addresses and phone numbers. PASS.
  2. *URLs* — `/physiotherapyandexercise` **200**; parent `bridgeschc.ca` **200**. The finder's note
     stands: it is a Wix site, so a `wp-json` 404 means nothing. PASS.
  3. *Catchment* — ⭐⭐ **the register row's catchment field was EMPTY; the CHC states it in its own
     site-wide banner: *"Serving the communities of **Fort Erie, Port Colborne and Wainfleet**."***
     Three municipalities, named, first-party. PASS.
  4. *In-population* — free one-on-one physiotherapy *"to treat physical conditions"*, with
     **self-referral**. Physical disability is in scope. PASS.
  5. *Contact* — **1485 Garrison Road, Fort Erie L2A 1P8 · (P) 905.871.7621 · (F) 905.871.9135**
     and **380 Elm Street, Port Colborne L3K 4P2 · (P) 289.479.5017 · (F) 905.835.7756** — read off
     the live page and matching CASON's directory. Two backends agree on both sites. PASS.
  6. *Currency* — CASON's **April 2026** directory lists it live with the same numbers; the page
     carries a named staff physiotherapist. PASS.
- **What moved:**
  - ⭐⭐ **Catchment, from nothing to three named municipalities — including WAINFLEET**, which is
    exactly the case the brief flags. A Wainfleet family is inside this CHC's stated community.
  - ⚠⚠ **But there is NO Wainfleet site.** The two clinic addresses are **Fort Erie** and **Port
    Colborne**. Verbatim: *"Exercise classes at **both the Fort Erie and Port Colborne locations**
    are open to the entire community."* **A Wainfleet family is served, and they drive** — roughly
    15–25 minutes to Port Colborne. Ship both facts together; "serves Wainfleet" alone would be
    misleading.
  - ⭐ **The eligibility gate is an INSURANCE test, verbatim, and the register row states it but the
    consequence is worth spelling out:** *"free physiotherapy services **to residents who do not
    have third-party health insurance**."* A family with a workplace benefits plan is **not**
    eligible for the free physio — an unusual gate that will surprise people.
  - ⭐ **Two different products on one page, with different gates.** The **physiotherapy** is
    insurance-gated and one-on-one; the **exercise classes** are *"open to the entire community"* —
    no insurance test — but *"in addition to registering for the class of your choice, the below
    forms are required for participation."* Do not merge them.
  - **Self-referral confirmed, verbatim:** *"**You can refer yourself** or be referred by a doctor
    or nurse practitioner using the intake forms below"*, via a **Physiotherapy Program Intake
    Form**. Self-referral is rare enough in this landscape to be the row's headline.
  - **Cost confirmed free.** Nothing refuted.
- **Catchment, per municipality:** **Fort Erie · Port Colborne · Wainfleet** (3 of 12), stated by
  the CHC. Sites in Fort Erie and Port Colborne only.
- **Dated facts:** none with an expiry.

---

### N117 Hospice Niagara
- **VERDICT:** SHIP-WITH-CORRECTION — **and the correction overturns the finder's own ⛔ warning in
  both directions**
- **Six tests:**
  1. *Entity* — Hospice Niagara, charity. Own domain with a **real 49-URL sitemap** (**200,
     8,162 B**); corroborated by healthline node 10166. PASS.
  2. *URLs* — ten pages fetched, all **200**: home, `/services`, `/living-well-at-hospice`,
     `/day-hospice`, `/grief-support-for-children-youth`, `/living-well-at-home`,
     `/palliative-care-outreach-team`, `/program-referral`, `/contact`, `/sitemap.xml`. PASS.
  3. *Catchment* — region-wide; **two open residences**, see below. PASS.
  4. *In-population* — people *"living with a life-limiting illness"* of any age, plus caregivers
     and bereaved families, including a **children and youth grief** stream. In scope as end-of-life
     and caregiver support; it is **not** keyed to developmental disability, and the row should say
     so plainly rather than imply a disability gate. PASS on that framing.
  5. *Contact* — **(905) 984-8766 · info@hospiceniagara.ca · The Stabler Centre, 403 Ontario Street,
     Unit 2, St. Catharines L2N 1L5 · Fax (905) 984-8242**, corroborated by healthline node 10166,
     which adds a **Care Coordinator line 905-684-9441**. PASS.
  6. *Currency* — the residence page carries a **2025** opening and an **early-2027** future plan.
     Strong. PASS.
- **What moved:**
  - ⭐⭐⭐ **THE FINDER'S ⛔ IS HALF RIGHT AND HALF WRONG, AND I HAVE BOTH SIDES.** The finder wrote:
    *"⛔ Do NOT ship 'Hospice Niagara has residences in St. Catharines, Fort Erie and Welland' on
    this evidence… The Welland entry has no descriptive text at all."* That is true **of the
    `/services` page**. But `/living-well-at-hospice` — a page the finder loaded and did not mine —
    resolves all three:
    - **St. Catharines Hospice — Stabler Centre, 403 Ontario Street.** *"**Opened in 2007**, this
      **10-bed** hospice residence offers private rooms…"* **OPEN.**
    - **Welland Hospice — "Maison Walker | Walker House – Welland", 65 Promenade Richelieu.**
      *"**Opened in 2025**, Walker House is a **10-bed** hospice residence located with **Foyer
      Richelieu, a bilingual long-term care home**. While we share the same building, Walker House
      is a separate space with its own dedicated team."* **OPEN — and the finder's evidence said it
      could not be shipped.** Each room *"has its own fireplace and outdoor patio."*
    - **Fort Erie —** *"A new hospice is coming to Niagara. **In early 2027, Willson House hospice
      will open in Fort Erie.** We need your help to purchase all the essentials…"* **NOT OPEN, a
      different name, and a fundraising campaign.**
    So: **the stale "Opening in 2024, co-located with Gilmore Lodge" line on `/services` is stale —
    the finder was right to refuse it — but the correct answer is not "only St. Catharines". It is
    two open residences (St. Catharines and Welland) and one planned for early 2027 (Willson House,
    Fort Erie).** Shipping the finder's conclusion would have hidden a 10-bed hospice from Welland,
    Port Colborne, Wainfleet and Pelham families.
  - ⭐⭐ **Day Hospice is VIRTUAL, and that changes its catchment completely.** Verbatim: *"**Virtual
    Day Hospice** offers several sessions every week."* Plus a *"Day Hospice Connecting email"*.
    Nothing in the pool says this. It means Day Hospice reaches **all twelve municipalities without
    a drive** — the single most useful fact for West Lincoln, Wainfleet and Pelham.
  - ⭐ **The $250 deposit is confirmed verbatim on the residence admission list** — *"A **$250
    deposit** for medication not covered by the Ontario Drug Benefit program and lab fees if
    required (**it will be returned if not used**)"* — while `/day-hospice` says *"All our programs
    and services are offered **at no cost**."* Both true; ship both, in that order.
  - ⭐ **Two exclusions nobody carried:** *"Hospice Niagara **does not offer court-mandated
    counselling services**. **We do not provide letters for legal purposes.** Certificates of
    attendance are issued only as applicable."*
  - ⭐ **Waiting, stated honestly by the organisation and worth quoting to a family:** *"**Being
    referred does not mean your loved one will immediately come to the residence.** The time needs
    to be right for everyone, and space needs to be available"*, and *"Admission is based on a
    variety of assessment factors, and **is not tied to the length of time on the referral list**.
    People who are most urgently in need are prioritized."*
  - **The self-referral line reads back exactly** — *"you do not need to wait for a nurse, doctor or
    someone on a healthcare team to suggest hospice care. **You can start the conversation and
    request a referral.**"*
  - ⚠ **Francophone note against the addendum:** Walker House is inside **Foyer Richelieu**, a
    bilingual LTC home, in **Welland** — one of the two municipalities O. Reg. 272/25 designates.
    That is a real francophone end-of-life route and should be linked to the CSCHN Welland row
    (N184). No designation claim is made for any other municipality.
- **Catchment, per municipality:** **residences in St. Catharines (403 Ontario St) and Welland (65
  Promenade Richelieu)** — 2 of 12 as places; **Day Hospice virtual — 12 of 12**; community
  programmes (Living Well at Home, Palliative Care Outreach, grief support) region-wide. **Fort Erie
  has no hospice residence today.**
- **Dated facts:** ⚠ **three, and each needs its tense fixed.** (1) *"Opened in 2007"* — St.
  Catharines, past, fine. (2) *"Opened in 2025"* — Walker House, Welland, **already open**; write
  "opened in 2025 and operating", never "opening". (3) ⚠ *"**In early 2027, Willson House hospice
  will open in Fort Erie**"* — **has not happened.** Write *"a third residence, Willson House, is
  planned to open in Fort Erie in early 2027 and is fundraising; there is no Fort Erie hospice
  residence today."* And **never carry the `/services` page's "Opening in 2024, co-located with
  Gilmore Lodge"** — it is superseded by name, partner and date.

---

### N164 West Niagara Mental Health Team
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — a hospital-based outpatient psychiatric clinic funded at **West Lincoln Memorial
     Hospital**. Own Squarespace site with a 19-URL sitemap; reached in the pool from **CASON's**
     `/about/partners/` — a second backend. PASS.
  2. *URLs* — `/`, `/what-we-do`, `/referral`, `/contact`, `/partners`, `/epi`, `/retirement`,
     `/sitemap.xml` all **200** with real bodies. The finder's note that `/community-connections`,
     `/dbtmf`, `/up-group` and `/aboutus` render empty stands — treat as JS-only, **not** as
     absences. PASS.
  3. *Catchment* — ⚠ **confirmed unresolvable from the site.** The `/referral` page carries the
     heading *"The geographic area of West Niagara"* followed by a Squarespace image with an
     **empty `alt` attribute**, and there is no text list of municipalities anywhere. Recorded as a
     gap. In Niagara usage "West Niagara" = **Grimsby, Lincoln, West Lincoln**. PASS as a stated
     gap.
  4. *In-population* — see the correction; the age bands and the exclusion list are the row.
  5. *Contact* — **169 Main Street East, Grimsby L3M 1P2/1P3 · T (905) 945-2253 x11440 · F (905)
     309-4446.** ⚠ **The postal-code conflict is confirmed live: `/contact` prints `L3M 1P3`, the
     site footer prints `L3M 1P2`.** Unresolved. PASS on the street address and phone.
  6. *Currency* — the *"We Have Moved Location to the NEW West Lincoln Memorial Hospital Site"*
     banner with wayfinding *"Enter the WLMH Building through the Emergency Department Doors"*, and
     the Dr. Stephen Webb retirement notice. PASS.
- **What moved:**
  - ⭐⭐⭐ **THE EXCLUSION LIST, and it is the most important sentence on the site for this project.
    The register row does not have it at all.** Verbatim, from `/what-we-do`: *"**We do not provide
    insurance, disability, parenting capacity, late onset psychiatric disorders, brain injury
    services, primary substance abuse disorder, primary eating disorders treatment, or forensic
    consultations/assessments.**"* **A family sent here for a disability assessment — for ODSP, for
    a benefits application, for a school decision — will be turned away**, and so will a family with
    an acquired brain injury (who belong at BIAN/BICR, N091). This is exactly the "the title is not
    the filter" failure the brief names.
  - ⭐⭐ **The age bands, all published, none in the register row:** *"Early Psychosis Intervention
    [EPI] (**ages 14-35**)"* · *"Transition Age Based Care (**ages 16-25**)"* · *"Adult Services
    (**ages >16**)"* · *"Substance use services - Adult (**>ages 25**)"* · *"Substance use services -
    Transition age youth (**ages 16-25**)"*. **The clinic's floor is 14 (EPI only) and otherwise
    16 — there is no children's service here.** The register row's `ages` field is empty.
  - ⭐ **EPI has a published response target:** *"People requiring these services are **rapidly
    triaged with a target of being seen within 10 days of referral**"*, for people with *"less than
    6 months of treatment with antipsychotic medications."*
  - ⭐ **Treatment is mostly GROUP-based:** *"**The majority of our talk-based treatments occur
    within a group.**"* And a consultation *"is usually **60 - 90 minutes** in duration."*
  - ⭐ **A physician-to-physician advice line that is not a patient route** — *"If you are a family
    physician or medical practitioner working in the West Niagara area and need advice or assistance
    with a patient… we can often provide recommendations on the phone."* Do not publish it as a
    family route.
  - **The referral route, the fax and the escape hatch all read back exactly**, including *"We are
    **not well equipped for 'drop-in' services**."* Nothing refuted.
- **Catchment, per municipality:** **West Niagara** — conventionally **Grimsby · Lincoln · West
  Lincoln** (3 of 12) — but the boundary is **published only as an image with an empty alt
  attribute**, so this must ship as *"the clinic serves 'the West Niagara area'; it publishes the
  boundary only as a map image, so confirm your address when you call"*. Clinic is in **Grimsby**,
  inside the new WLMH.
- **Dated facts:** the move to the new WLMH site is **complete** ("We Have Moved"), so write it in
  the past tense with the wayfinding attached. Dr. Webb's retirement is announced, not scheduled —
  do not carry an individual clinician.

---

### N154 City of Welland × Community Living Welland Pelham inclusive summer camp
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Community Living Welland Pelham (CLWP) + City of Welland. `grep -c "Community Living
     Welland" data/*.csv` → **0 across every file. NEW.** PASS.
  2. *URLs* — `clwp.ca/services/for-children/` **200, 24,917 B**; `clwp.ca/contact/` **200**.
     ⚠ **The dead City link is still on the page, verbatim in the HTML:
     `https://wellness.welland.ca/camp.asp`** — the finder's TLS failure and chrome-404 report
     stands. **Do not publish it.** PASS.
  3. *Catchment* — verbatim: *"Community Living Welland Pelham currently provides these supports to
     approximately **100 children** and their families in the **Welland and Pelham** area"*, and the
     org-level line *"Community Living provides supports and services to people with Intellectual
     Disabilities, their families and the community of **Welland and Pelham**."* PASS.
  4. *In-population* — intellectual disability, explicitly. PASS.
  5. *Contact* — ⭐ **three addresses and three numbers, none of which the register has beyond the
     main line:** Head Office **535 Sutherland Avenue, Welland L3B 5A4 · 905-735-0081 · fax
     905-735-9431 · communityliving@cl-wellandpelham.ca**; Employment Services **Seaway Mall, 800
     Niagara Street Suite RR1, Welland L3C 5Z4 · 905-732-1023**; Executive Director Leslie Monger
     and Director of Adult Services Amy Norman both on 905-735-0081. PASS.
  6. *Currency* — `wp-json modified` **2026-01-26**; the partnership is described as *"For over 10
     years."* PASS.
- **What moved:**
  - ⭐⭐ **THE EXCLUSION, verbatim, and the register row does not have it:** *"For over 10 years,
    Community Living Welland Pelham has partnered with the City of Welland to provide an inclusive
    camp experience for **youth supported by the association**."* **You must already be a CLWP
    client.** A Welland family with a newly diagnosed child cannot simply register for this camp —
    they go through Contact Niagara first. The register's `route` field implies exactly that path
    but never states the gate.
  - ⭐ **Ages published: "Summer Camp (4 – 12)."** The register row's `ages` field is empty and the
    finder's rationale says 4–12; now sourced.
  - ⭐⭐ **Contact Niagara again, and the register carries the wrong-shaped number.** CLWP: *"Referrals
    for Family Support for children **ages 0 and up to 18** are to call **Contact Niagara at
    905-684-3407**."* The register's N154 route says *"referral via Contact Niagara 905-684-3407"* —
    correct — but see N076, where the **respite** referral number is **1-800-933-3617**. Two numbers,
    one body; carry both and say which is which.
  - ⭐ **Three sibling programmes on the same page that no row in the batch carries**, all
    disability-gated and all Welland/Pelham: **Youth Experiencing Summer (YES), ages 13–21** —
    *"a summer experience… to explore work options to help each person determine interests, build
    on skills and to develop an understanding of what it means to work"* · **We:Act** (high-school
    youth, supported by the Branscombe Family Foundation) · **Re:Action for Inclusion**
    (`reaction4inclusion.com`, Community Living Ontario). **YES fills the 13–21 gap that the YMCA's
    Helping Hands (5–12, N132) and this camp (4–12) both leave open.**
  - ⭐ **Family Support's scope, verbatim, and it is caregiver-facing:** *"Support in connecting with
    other community agencies and resources"* and *"**Supporting families with school and
    educational planning. This support could include advocacy, education and parent training.**"*
  - **Funding acknowledgement:** *"We would like to thank the **Niagara Community Foundation** for
    their support of our Summer Camp Program"* — the same funder as N114 and N087. Currency
    evidence, not eligibility.
- **Catchment, per municipality:** **Welland · Pelham** (2 of 12), stated twice by the agency.
  **Pelham is one of the small municipalities the brief flags, and this is one of only two rows in
  the batch that positively serves it** (the other is N030's NT+).
- **Dated facts:** the City camp page is dead, so there is no 2026 season date to carry. Ship as
  *"the partnership has run for over ten years; confirm the current season with CLWP on
  905-735-0081"* — do not assert a 2026 camp ran.

---

### N229 Day Treatment (Pathstone Mental Health)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Pathstone Mental Health, Niagara's child and youth mental health **Lead Agency**
     (the term appears in its own site navigation). ⚠ **`grep -c "Pathstone" data/*.csv` → 0 in
     every file. Pathstone is not carried at all**, which makes this and N093 leaf rows hanging off
     a missing parent. PASS on the entity, FLAG on the gap.
  2. *URLs* — `pathstonementalhealth.ca/service/day-treatment/` **200, 47,452 B**, `modified`
     2025-09-29. ⚠ Two service slugs I guessed (`/service/walk-in-clinics/`,
     `/service/access-and-intake-for-child-and-youth-services/`) **404** — that is my guess failing,
     **not** an absence; both appear in the site's own navigation under different slugs. PASS.
  3. *Catchment* — see below; this is the row's headline and it is **not** region-wide in the way
     the register implies.
  4. *In-population* — verbatim: *"clients facing challenges with mental health that may be
     exacerbated by trauma demonstrated by behavioural and/or social-emotional lagging skills, and
     potentially, learning areas that hinder academic progress and socialization within the school
     setting."* Child and youth mental health with school-functioning impact. PASS.
  5. *Contact* — ⚠ **the register row carries NO contact at all**, and the service page carries
     none either. Route is via Pathstone intake. → **This must not ship without a number**; take
     Pathstone's main intake from the parent row when it is created. FLAG.
  6. *Currency* — page `modified` **2025-09-29**. PASS, adequate.
- **What moved:**
  - ⭐⭐ **Program duration, verbatim, and it is the fact a parent needs before consenting:** *"The
    program duration is tailored to individual treatment needs, **generally spanning one school
    year**. The goal is to equip children and youth with skills and strategies for **successful
    reintegration into a regular classroom**."* This is a **year out of the child's regular school**
    — the register row does not say how long it lasts or that reintegration is the exit.
  - ⭐⭐ **The register's location claim is more specific than the source supports.** Register:
    *"up to Grade 8 at Mountainview (**Thorold/Welland**), Grades 9–12 at six secondary schools."*
    Live page: *"For children up to Grade 8, classes are held at **our Mountainview site or two
    community schools**, while youth from Grade 9 to 12 attend classrooms at **six different
    secondary schools throughout Niagara**."* The page **does not name Thorold or Welland**, does
    not name the two community schools, and does not name the six secondary schools. **Eight of the
    nine delivery sites are unpublished.** Carry it as *"delivered at Pathstone's Mountainview site
    plus two unnamed elementary and six unnamed secondary schools across Niagara — ask which school
    serves your child"*, not as a municipality list.
  - ⭐ **What the classroom actually is:** *"**small class sizes**, an **inter-professional team**
    facilitates treatment and education"* and *"**Families actively engage in treatment planning,
    training, and counseling**"* — parent participation is expected, not optional.
  - **Cost** is not published; as a Lead-Agency child and youth mental health service it is
    provincially funded, but **do not write "free" without a source.**
- **Catchment, per municipality:** *"throughout Niagara"* for the secondary stream — but with the
  schools unnamed, **no municipality can be confirmed or excluded.** The only named site is
  Mountainview. This is a genuine not-region-wide risk and the finder was right to flag it; I can
  neither confirm nor refute the twelve. → **gap, and a phone question.**
- **Dated facts:** *"generally spanning one school year"* is a duration, not a date — safe as
  written.

---

### N093 Live In Treatment Services (LITS) — Pathstone, Rotary House, Niagara Falls
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. *Entity* — Pathstone Mental Health. Not carried (see N229). PASS on entity.
  2. *URLs* — `pathstonementalhealth.ca/service/lits/` **200, 47,210 B**. PASS.
  3. *Catchment* — ⚠ **not stated anywhere on the page.** The **location** is Rotary House, 6432
     Thorold Stone Rd., Niagara Falls — that is a site, not a catchment. As a Lead-Agency
     residential bed it is presumably Niagara-wide, but **the source does not say so.** THIN.
  4. *In-population* — *"an intensive treatment model where **youth live on-site** and engage in
     mental health goal-related treatment."* Youth mental health. PASS.
  5. *Contact* — ⛔ **NONE. The page publishes no phone, no email, no referral route**, and the
     register row carries none either. **`low` on a required item.**
  6. *Currency* — `modified` **2024-01-23** — the oldest artifact in the batch, **two years and
     seven months** before today. For a **residential** service, that is thin.
- **What moved:**
  - ⚠⚠ **The entire live page is ONE sentence.** I read it in full: *"Our Live-In Treatment Services
    (LITS) program, located at Rotary House in Niagara Falls, is an intensive treatment model where
    youth live on-site and engage in mental health goal-related treatment. The primary aim is to
    provide opportunities for learning and developing new skills and strategies that can be
    seamlessly integrated back into the family home."* **That is all of it.** There is **no age
    band, no length of stay, no referral route, no cost, no catchment, and no phone number** —
    for a programme where a family hands over their child to live somewhere else.
  - The finder marked this **HIGH** confidence. **The existence is high; the operational layer is
    absent**, and the register row reflects that honestly (it has only a `urls` field). The
    finder's "high" is high-on-existence, not high-on-usability — exactly the two-verdicts-in-one-
    word case the brief warns about.
  - **Ships THIN, with the gap tracked**, because a residential youth mental-health bed in Niagara
    is worth naming even without detail — but it must be written as *"Pathstone runs a live-in
    treatment programme for youth at Rotary House in Niagara Falls; Pathstone publishes no ages,
    length of stay, cost or referral route for it — go through Pathstone's intake"*, and the
    unknowns must be visible to the reader, not smoothed.
  - → **phone ledger: ages, length of stay, referral route, cost, and whether it serves all twelve
    municipalities.**
- **Catchment, per municipality:** **unestablished.** Located in Niagara Falls. Do not assert
  twelve.
- **Dated facts:** none published. The page's own `modified` date (2024-01-23) should be carried as
  the freshness stamp so the staleness is visible.

---

### N147 Special Services at Home (SSAH) — Niagara Children's Centre as agency administrator
- **VERDICT:** SHIP-WITH-CORRECTION — **a genuinely missing operational row, and the biggest
  program-mechanics gain in the batch**
- **Six tests:**
  1. *Entity* — Niagara Children's Centre, the region's children's treatment centre. ⚠ **Not
     carried:** `grep -ic "Children's Centre" data/` → 1 / 1, and **both hits are Hamilton's Ron
     Joyce Children's Health Centre.** NEW. PASS.
  2. *URLs* — `niagarachildrenscentre.com/SSAH` **200, 32,661 B**. PASS.
  3. *Catchment* — the SSAH programme is provincial; **the agency-administration service is gated
     on being an NCC client** (below). PASS with the gate stated.
  4. *In-population* — *"helps families caring for a child with a **developmental and/or physical
     disability**"*, under 18. Squarely in population. PASS.
  5. *Contact* — **SSAH@niagarachildrenscentre.com · 905-688-1890 ext. 121**; reception
     **905-688-3550**; **567 Glenridge Avenue, St. Catharines L2T 4C2**; ⭐ **hours the register
     does not have: Monday–Thursday 8am–8pm, Friday 8am–5pm** — evening access four days a week,
     which matters for a working caregiver. PASS.
  6. *Currency* — live page carrying the current MCCSS eligible/ineligible expense lists. PASS.
- **What moved:** — **Layer 1 already carries `prog_ssah` (provincial),
  `prog_erinoak_ssah_fund_management` (Peel/Halton) and `prog_clh_passport_ssah_fund_mgmt`
  (Hamilton). There is NO Niagara administrator row. This is that row, and the operational detail
  below is what makes it worth having.**
  - ⭐⭐⭐ **THE PAYMENT CALENDAR, verbatim — nothing else in Layer 1's SSAH rows has this:**
    *"Invoices **MUST be submitted by the 10th of the month** for payment that month. **If the 10th
    falls on a weekend, the invoices must be submitted by 8 p.m.** Invoices received after this date
    will be processed the following month. **The reimbursement/payment date is 5 business days after
    the 15th of the month.**"* And *"**A separate invoice for EACH worker** must be submitted."*
  - ⭐⭐⭐ **THE CONTRAST WITH HAMILTON, AND IT IS THE MOST IMPORTANT SENTENCE ON THE PAGE.** Carried
    row `prog_clh_passport_ssah_fund_mgmt` (Community Living Hamilton) says CLH *"will front the
    cost of any eligible purchases… so you're never stuck paying out of pocket."* **Niagara
    Children's Centre does the opposite, verbatim:** *"Note: **in both cases, families must pay for
    the service/equipment upfront and then submit invoices for reimbursement. The Ministry of
    Children, Community and Social Services and Niagara Children Centre will not pay on behalf of
    families.**"* **A Niagara family without float cannot use SSAH the way a Hamilton family can.**
    That is a real, cross-area inequality and it should be carried as such.
  - ⭐⭐ **The agency-administration service has a client gate:** *"**Niagara Children's Centre offers
    this service to families of Centre clients.**"* Not open to any Niagara family.
  - ⭐⭐ **The two-letter approval sequence, which explains a delay families otherwise experience as
    silence:** *"Once families have been approved for SSAH, Niagara Children's Centre along with
    the family will receive a letter stating approval into the program. **The funding amount will
    not yet be indicated and the family cannot yet submit expenses for reimbursement.** Once
    families receive an **additional letter with their approved amount**, Niagara Children's Centre
    will contact the family and: Mail a **batch of invoices** that must be used… Mail an **EFT
    form**… The EFT form must be returned to the Centre promptly **along with a void check before
    expenses can be reimbursed**."*
  - ⭐ **The election is made on the application form:** *"Niagara Children's Centre **must be
    selected on the application under Administration of funding**."* Get it wrong and you are
    self-administered. And *"Any family may **switch** from Niagara Children's Centre administered
    funding to self-administered funding (or the reverse) **at any time**."*
  - ⭐ **NCC runs SSAH application help:** *"Niagara Children's Centre provides assistance for
    completing SSAH applications through **regular virtual or in-person workshops**."*
  - ⭐ **Eligibility, restated locally and one clause is worth carrying:** resident of Ontario ·
    *"ongoing functional limitations as a result of a disability"* · *"require support beyond what
    is a normal family responsibility"* · *"live at home… **but not reside in a Ministry-funded
    residential setting**"*; *"**There are no income requirements**"*; the application *"**must
    include medical documentation clearly confirming the diagnosis**."*
  - ⭐ **Who can be paid, verbatim — a question this project gets asked constantly:** *"Hire a worker
    directly · Work with an agency… · **Hire a family member who is over the age of 18 and not the
    primary caregiver, parent, step-parent or spouse**."*
  - ⭐ **Named ineligible items that families routinely try to claim:** *"Dental care and related
    services · Private school tuition · Transportation expenses (for example, car payments, transit
    fares) · Holiday costs and travel (**while camp fees for the child with a disability are
    eligible, costs for the entire family to attend a family camp are not**) · Items… funded through
    other government programs… **or co-pays for those items** · Supports and services provided
    outside the province of Ontario."*
  - ⭐ **Named eligible items:** camp expenses · overnight respite · daytime-programme respite ·
    **before/after school care and care during PA Days, March break and summer** · household help
    while the caregiver cares for the child · **caregiver training** · sensory items · tutoring.
  - **The Centre's own disclaimer, worth respecting in the row:** *"If there are any discrepancies
    between the information on our website and the MCCSS website, **please follow the Ministry's
    official guidelines**."*
- **Catchment, per municipality:** SSAH itself is provincial (all twelve). **The NCC administration
  service reaches only NCC clients**, from **567 Glenridge Ave, St. Catharines** — so a West
  Lincoln or Fort Erie family that is not an NCC client self-administers. Say both.
- **Dated facts:** the **10th of the month** submission cut-off and the **5 business days after the
  15th** payment date are recurring monthly rules — phrase them as monthly, not as dates.

---

### N089 VOICE for Children Who Are Deaf and Hard of Hearing — HHNP Chapter
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. *Entity* — provincial charity, **Charity # 123609364 RR 0001** in its own footer; holds a seat
     on the **DSBN's SEAC** per the board's 2026-27 Special Education Plan — a governmental
     backend. Two backends. PASS.
  2. *URLs* — `/` **200**, `/Chapters` **200, 8,451 B**, `/Financial-Resources` **200**.
     `/Member-chapters` **404**, linked from its own home page — confirmed. PASS.
  3. *Catchment* — the chapter is *"**Hamilton, Halton, Niagara, Peel (HHNP)**"* — **one chapter
     for four regions**, which is the thinness. The DSBN SEAC seat is what makes it Niagara-relevant.
     PASS, thin.
  4. *In-population* — children who are deaf or hard of hearing. Sensory disability. PASS.
  5. *Contact* — ⚠ **one volunteer, one free email address.** Verbatim from `/Chapters`:
     *"Hamilton, Halton, Niagara, Peel (HHNP) — **Lesley Hrbacek — hhnpvoicechapter@yahoo.com**."*
     **No phone. No address. A Yahoo address for a four-region chapter.** Provincial office: 478
     Dundas St. West, P.O. Box 30045, Oakville L6H 6Y3, admin@voicefordeafkids.com. THIN.
  6. *Currency* — site footer © **2023** and a 404 in its own nav, against a **2026-27 DSBN Special
     Education Plan** naming it with a Niagara representative (Tessa Alexander) and a live **VOICE
     Camp 2026** registration. The board-side artifact carries it. PASS, thin.
- **What moved:**
  - ⭐ **A new line from `/Chapters` that reframes what a "chapter" is here:** *"**Don't live in one
    of the above regions? Consider starting your own chapter!** Contact us at
    admin@voicefordeafkids.com with the subject line 'New Chapter.'"* Chapters are **volunteer-
    formed**, not staffed offices. That is why one covers four regions and why its contact is a
    personal Yahoo address — and it means **chapter activity in Niagara specifically cannot be
    assumed**, which is exactly the finder's own medium-high caveat, now with a mechanism behind it.
  - **The two roles must not be merged.** VOICE is (a) a **provincial charity** with resources, a
    camp and a financial-resources page, and (b) the **named SEAC seat-holder on the DSBN** — the
    route for a Niagara parent contesting a special-education decision on a hearing exceptionality.
    **(b) is the Niagara-specific value and it is board-side, not chapter-side.** Ship it that way.
  - ⭐ **The `/Financial-Resources` lead is a Layer 1-shaped item in its own right** — the **Keller
    Fund**, *"funding to help cover the cost of hearing aids **NOT covered under the assistive
    devices program**"*, i.e. a named top-up over ADP. Flagged for the orchestrator; not verified
    here.
  - ⚠ **Cross-check with N192:** the Infant Hearing Program's Niagara delivery agent is the Niagara
    Children's Centre and its diagnostic audiology is in Hamilton. VOICE is a **parent/advocacy**
    body, not a service provider. Do not let the two rows imply VOICE delivers therapy.
- **Catchment, per municipality:** the **DSBN catchment = all twelve** for the SEAC route (DSBN is
  the region-wide English public board). The **chapter** covers Hamilton/Halton/Niagara/Peel with
  one volunteer and no Niagara address — no municipality has a local presence.
- **Dated facts:** *"VOICE Camp 2026"* — carry only if the registration is still open; I did not
  open that page. The DSBN plan is the **2026-27** edition and is current for the school year now
  starting.

---

### N193 Services disponibles en français (Niagara Children's Centre)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Niagara Children's Centre (see N147 — **not carried**, a spine gap). PASS.
  2. *URLs* — `/servicesavailableinfrench` **200, 27,775 B**; a parallel `/fr/…` tree exists in the
     sitemap. PASS.
  3. *Catchment* — verbatim: *"Les enfants habitant dans **la région du Niagara** sont
     admissibles."* All twelve. PASS.
  4. *In-population* — verbatim: *"services de réadaptation et de soutien pour les enfants et les
     jeunes ayant des **délais et des troubles physiques, de développement et de communication**."*
     PASS.
  5. *Contact* — **905 688 1890, poste 110**; **567 Glenridge Ave, St. Catharines L2T 4C2**;
     info@niagarachildrenscentre.com. PASS.
  6. *Currency* — © **2026** in the page footer; in the live sitemap alongside 2025–26 programme
     pages. PASS.
- **What moved:**
  - ⭐⭐ **The honesty caveat is stronger than the register records it, and it is the whole point of
    the row.** Verbatim: *"Niagara Children's Centre est dévoué à accroître notre capacité à
    soutenir les clients et les familles qui souhaiteraient bénéficier de services en Français.
    **Il faudra encore quelques années pour atteindre cet objectif**, toutefois, nous prenons les
    mesures nécessaires pour y parvenir."* — *several more years* before the goal is reached. The
    register says "still building capacity"; the source says **years**.
  - ⭐⭐ **The split, verbatim, and it is the operative fact:** *"**Les services d'orthophonie sont
    disponibles en français. Des services d'interprètes seront disponibles pour tous les autres
    services de thérapie.** Veuillez nous indiquer si vous avez besoin de nos services en
    français."* **Speech-language therapy in French; everything else through interpreters.** Ship
    that sentence, not "French services available."
  - ⚠⚠ **AGAINST THE ADDENDUM — this must not be written as a designation.** Niagara Children's
    Centre is in **St. Catharines**, which **O. Reg. 272/25 does not designate** (Port Colborne and
    Welland only), and NCC is not a designated agency under O. Reg. 398/93 (CSCHN is — see N184).
    **This is a voluntary service offering, not an FLSA entitlement**, and a francophone family has
    no designation to invoke here. The row must say so, or it will read as a right.
  - **The register's 0–21 age range** is not restated on this page; it is the Centre's general
    range. Attribute it to the Centre, not to this page.
  - ⚠ **The one place with a French-language entitlement in Niagara is CSCHN Welland (N184)**, and a
    francophone family wanting more than speech therapy in French should be routed there. Link the
    two rows.
- **Catchment, per municipality:** **all twelve** (*"la région du Niagara"*), delivered from
  St. Catharines. Note it is one site.
- **Dated facts:** *"Il faudra encore quelques années"* is undated by design — carry it as the
  Centre's own stated position **as read on 2026-08-22**, since it will presumably change.

---

### N234 Vision Loss Rehabilitation Canada — St. Catharines clinic
- **VERDICT:** SHIP-WITH-CORRECTION — **new Niagara row; the carried `loc_vlro_halton_peel` is the
  wrong catchment and must not be stretched**
- **Six tests:**
  1. *Entity* — VLRC, the CNIB-affiliated healthcare arm. ⭐ **Registry witness the register did not
     have: "Charitable Registration No. **708628896RR0001**"** in the site footer. PASS.
  2. *URLs* — `visionlossrehab.ca/en/locations` **200, 10,535 B**. PASS.
  3. *Catchment* — ⚠ **confirmed NOT stated.** I read the whole locations register: it lists the
     St. Catharines clinic with address, phone, fax and hours and **no service area**. The finder's
     "catchment prose thin" is exactly right and I could not close it. THIN.
  4. *In-population* — vision loss rehabilitation; population-definitional. PASS.
  5. *Contact* — **245 Pelham Rd, "Unite" 204C, St. Catharines ON, L2S 1X8** (the typo *"Unite"* for
     *"Unit"* is on their own page — carry "Unit"); **Telephone 1-844-887-8572**; ⭐ **Fax
     905-687-7292** (new); *"Hours: Services by Appointment, Monday to Friday, 8:30 - 4:30."*
     ⚠⚠ **There is no local phone number, and the site says so:** *"**Most of our office telephone
     numbers will route to our Contact Centre.** Our expert Contact Centre team members can answer
     your questions… and when needed, refer you to a member of our team."* A caregiver dialling
     expecting St. Catharines gets a national queue. PASS with that stated.
  6. *Currency* — live locations register read **2026-08-22**; footer © **2026**. PASS.
- **What moved:**
  - ⭐⭐ **`grep -iE 'CNIB|Vision Loss' data/*.csv` → the carried local row is `loc_vlro_halton_peel`,
    which is the wrong catchment for a Niagara family.** A St. Catharines clinic exists and is not
    carried. **Add the Niagara row; do not widen the Halton/Peel row's catchment**, because these
    are separate clinics with separate addresses.
  - ⭐ **The national Contact Centre routing** (above) — the single most useful operational
    correction on this row, and it was not in the register.
  - ⭐ **New: fax 905-687-7292**, and the **Hamilton** clinic at 565 Sanatorium Rd, Unit 207, L9C
    7N4 — relevant because Hamilton is a covered area and the two clinics should not be confused.
  - ⚠ **Cost and ages remain "VLRC standard, confirm" — I could not confirm either** from the
    locations register, and the register row flagged both for the verifier. They stay open. →
    **phone ledger: is there a fee, and what is the age range?** Ship thin on both; **do not write
    "free"** on a standard-practice assumption.
- **Catchment, per municipality:** **unestablished**. One clinic, in **St. Catharines**. The
  twelve-municipality reach the register asked me to confirm is **not confirmed** — the source
  publishes no service area. Ship as *"a clinic in St. Catharines; VLRC does not publish which
  municipalities it serves from that site."*
- **Dated facts:** none.

---

### N235 March of Dimes Canada — After Stroke / SOS Niagara
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. *Entity* — March of Dimes Canada. `grep` → **13 March of Dimes hits in `data/`, none Niagara**
     — the organisation is carried, the Niagara limb is not. PASS.
  2. *URLs* — `afterstroke.ca/support-groups-2/` **200, 23,825 B** — the peer-support directory,
     which is the actual evidence. PASS.
  3. *Catchment* — the directory row reads exactly: *"**Survivors of Stroke (SOS) Niagara ·
     In-person · March Of Dimes Canada · Ontario**"*. **"Niagara" is the entire geographic claim** —
     no municipality, no venue, no meeting time. THIN.
  4. *In-population* — stroke survivors and their caregivers; population-definitional; adults.
     ⚠ The directory's own filter set is *"Survivor of stroke **or other brain injury** · Caregiver ·
     Family and Friends · Young stroke survivor"* — broader than "stroke". PASS.
  5. *Contact* — ⛔ **NONE published on the directory row.** No phone, no email, no venue. Intake is
     the national `afterstroke.ca`. **`low` on a required item as a *local* row.**
  6. *Currency* — live 2026 directory; this does close the finder's "2021 is the only dated
     evidence" gap **for the listing**, not for the group's meeting schedule. PASS, thin.
- **What moved:**
  - ⚠ **The register says the SOS Niagara listing "was read via search-result synthesis." I read the
    directory page itself** and the listing is genuinely there — **but it carries nothing beyond the
    name, "In-person", and "Ontario".** The currency assist is real; the operational content is not.
  - ⭐ **Five national ONLINE groups are on the same directory and they DO reach all twelve
    municipalities without travel**, which is more actionable for West Lincoln/Wainfleet/Pelham than
    an in-person group with no published venue: **Caregivers of Stroke Survivors · Life Partners of
    Stroke Survivors · Stroke Community Conversation · Young Adults Living with Stroke · Young
    Stroke Survivors: Wisdom Circle.** The page even says so: *"If there are no peer support groups
    in your area, scroll down for information about our **national online groups**."*
    **The caregiver-specific groups are directly this project's user.**
  - **The NCF $40,000 grant** *"expanding the After Stroke program throughout Niagara Region"* is
    funder-side evidence of intent; it is **not** evidence of a current meeting. Do not conflate.
  - Ships **thin**: name the group, say it is in-person somewhere in Niagara with **no published
    venue or schedule**, route through `afterstroke.ca`, and lead with the online groups.
    → **phone ledger: where and when does SOS Niagara meet?**
- **Catchment, per municipality:** SOS Niagara — *"Niagara"*, **no municipality identifiable**. The
  national online groups — all twelve.
- **Dated facts:** none published; the absence of a schedule is itself the finding.

---

### N187 CSCHN Sécurité alimentaire (Welland)
- **VERDICT:** SHIP-THIN — **attach to the CSCHN Welland site (N184), not as a standalone
  disability row**
- **Six tests:**
  1. *Entity* — Centre de santé communautaire Hamilton/Niagara, a designated agency under O. Reg.
     398/93 (see N184). PASS.
  2. *URLs* — ⚠ **the register's URL is a redirect and the finder recorded it as a direct 200.**
     `https://www.cschn.ca/securite-alimentaire/` returns **200, 178,591 B — but `url_effective` is
     `https://www.cschn.ca/promotion-de-la-sante/securite-alimentaire/`.** Carry the
     `/promotion-de-la-sante/` path. PASS after repointing.
  3. *Catchment* — **Welland**, stated per programme: Good Food Box *"**Offert à Welland**"*;
     collective kitchen *"ayant lieu à **notre site de Welland**"*; pop-up market *"à nos sites de
     Welland et de Hamilton"*. PASS.
  4. *In-population* — ⛔ **NO disability eligibility, confirmed by reading all four programmes.**
     The finder is right and honest about this. It is a food-security service at a francophone CHC,
     and it belongs to the **N184 Welland site row** as part of that site's service list, not as a
     disability programme.
  5. *Contact* — Good Food Box: **Kristopher, 905-734-1141 poste 2323**. Collective kitchen:
     **Rachel, 905-734-1141 poste 2219**. Main: 905-734-1141, 810 rue East Main, Welland L3B 3Y4.
     PASS.
  6. *Currency* — ⭐ **the strongest dated artifact of any row in this batch:** seven published 2026
     pop-up market date pairs. `wp-json modified` 2026-03-10. PASS.
- **What moved:**
  - ⭐⭐ **A hard accessibility barrier the register does not name, and it is the one that matters
    for this project's families:** the Good Food Box is **pickup only** — *"venir ramasser votre
    boîte ici ou dans l'un des autres sites partenaires"* — **no delivery option is published
    anywhere on the page.** For a family whose care receiver cannot travel, a pickup-only food
    programme in Welland is not a food programme.
  - ⭐ **The language trap, on the org's own page, verbatim:** the ordering site is *"**Commander
    votre boîte (en anglais seulement)**"* — **a francophone health centre's food programme orders
    through an English-only website.** The register notes it; it deserves to be carried as a
    published fact, because it is exactly the kind of thing a francophone caregiver hits.
  - ⭐ **The 2026 pop-up market dates, all seven, and one falls in the next week:** *"23 et 24 avril
    2026 · 28 et 29 mai 2026 · 25 et 26 juin 2026 · 23 et 24 juillet 2026 · **27 et 28 août 2026** ·
    22 et 23 octobre 2026 · 26 et 27 novembre 2026"* — plus *"N'oubliez pas d'apporter vos sacs
    réutilisables!"* ⚠ **There is no September date** — the published list skips September. That is
    the source's own gap, not mine.
  - ⭐ **The fourth programme, which the register names but does not describe:** *"**Jardin
    communautaire** — De la terre à la table. Venez prendre soin de A à Z du jardin communautaire."*
    Participatory, not a hamper.
  - **Prices**: *"produits frais et abordables"* / *"à prix réduits"* / *"à petits prix"* — **no
    dollar figures anywhere.** Ship thin on cost.
- **Catchment, per municipality:** **Welland only** (1 of 12) for all four programmes; the pop-up
  market also runs at the Hamilton site. Welland is one of the two O. Reg. 272/25 designated
  municipalities, which is why the francophone service is here — but note the designation attaches
  to the **agency** (O. Reg. 398/93) and to Welland/Port Colborne as **areas**; no claim beyond that.
- **Dated facts:** ⚠ **the next pop-up market is 27–28 August 2026 — five days from today
  (2026-08-22) and it has NOT happened.** Phrase as *"the next published dates are 27–28 August
  2026, then 22–23 October and 26–27 November 2026"*. The April, May, June and July dates are past
  and must read as past.

---

### N072 StopGap Ramp Foundation programmes (NOTL · Niagara Falls · Fort Erie)
- **VERDICT:** SHIP-WITH-CORRECTION — **and the correction is that the ramps are not free the way
  the row implies**
- **Six tests:**
  1. *Entity* — the StopGap Foundation. ⭐ **Registry witness: "Charity registration number
     **846755239RR0001**"** in its own footer; *"registered as a Canadian charity in **October
     2013**"*. Plus the Fort Erie Accessibility Advisory Committee minutes — a municipal
     governmental backend. Two backends. PASS.
  2. *URLs* — `stopgap.ca/` **200**; `stopgap.ca/request-a-ramp/` **200**;
     `stopgap.ca/our-community-ramp-projects/` **200** but renders only navigation to a fetch
     (JS-only) — **not an absence**. PASS.
  3. *Catchment* — national foundation; the **Niagara delivery is municipality-by-municipality**,
     per the Fort Erie AAC minutes of **30 June 2026**. PASS.
  4. *In-population* — single-step barrier removal for wheelchair and mobility-device users. ⚠ The
     finder's framing is right and now confirmed by the application flow itself: **the applicant is
     the building owner, not the family.** `Request a Ramp` asks you to *"Take a photo of the entire
     **storefront**"* and to *"select your **location type**"*. **This is an access programme, not a
     benefit a caregiver claims.** PASS on that framing only.
  5. *Contact* — via `stopgap.ca` and, in Niagara, via each municipality's accessibility
     coordinator. Main office: Centre for Social Innovation, Toronto. Free pickup at **49 Cameron
     Street, Toronto**. PASS, thin locally.
  6. *Currency* — Fort Erie AAC minutes **30 June 2026**; the Foundation's own site says *"We
     presently have populated the world with **2000+ ramps**"* and *"We are currently accepting
     online orders!"*. PASS.
- **What moved:**
  - ⭐⭐ **RAMPS ARE NOT FREE ON THE INDIVIDUAL ROUTE, and the register's rationale says "free
    custom-built portable wheelchair ramps".** The Foundation's own `Request a Ramp` page:
    *"**Approximate pricing for standard ramps (34″ width): $350 – $475** depending on step height
    (between 2"- 7")"*, plus *"Free pick up at 49 Cameron Street in **Toronto**"*, *"Delivery Zone 1
    – $30"*, *"Delivery Zone 2 – $60"* — **and both delivery zones are in the GTA; a Niagara orderer
    pays "Shipping via UPS – Shipping costs vary depending on ramp size."* Free ramps exist **only
    inside a sponsored Community Ramp Project round**, which is what the Fort Erie minutes describe.
    **Carry both routes and say which is which**, or a Niagara business owner reads "free" and gets
    a $350–$475 invoice plus UPS.
  - ⭐ **Turnaround, verbatim:** *"You can expect to receive your ramp **within 4-6 weeks after you
    have completed payment** for your order."* Payment precedes production.
  - ⭐ **A spatial requirement that decides whether a ramp helps at all:** *"You will need **42″ of
    space in addition to the length of the ramp (which is 6 times the height of the step)** to
    provide a turning space that works for many mobility aids, **though not all**."* A 7″ step needs
    42″ of ramp plus 42″ of turning space.
  - **The Fort Erie AAC quote stands unaltered** — *"Niagara-on-the-Lake has begun a second round of
    applications… Niagara Falls is preparing to begin their program… St. John's Stevensville United
    Church is lending one of their ramps for the video."*
  - ⚠ **I could not enumerate the Niagara community projects from StopGap's own site** — the
    Community Ramp Projects page is JS-rendered and returned navigation only. The municipal minutes
    remain the sole evidence for the three Niagara programmes. Recorded as a gap.
- **Catchment, per municipality:** **Niagara-on-the-Lake** — second application round open ·
  **Niagara Falls** — *"preparing to begin"*, i.e. **not yet running** · **Fort Erie** — the AAC has
  a waitlist item. 3 of 12, at three different stages. The other nine have no StopGap programme on
  this evidence.
- **Dated facts:** ⚠ **all three stages are as-of 30 June 2026 and two are in motion.** Write:
  *"as of the Fort Erie Accessibility Advisory Committee's 30 June 2026 minutes, NOTL had opened a
  second round of applications, Niagara Falls was **preparing to launch** its programme, and Fort
  Erie had a waitlist."* Do **not** write that Niagara Falls has a ramp programme — it did not, on
  that date.

---

### N087 The Willow Community Support Services (Willow Arts Community)
- **VERDICT:** REJECT — **fails tests 2 and 5 after seven domain probes and a registry attempt; the
  entity is real, the door is not findable**
- **Six tests:**
  1. *Entity* — **PASS on funder evidence only.** Six years of Niagara Community Foundation grants
     (2021, 2022 via Project SHARE, 2023 ×2, 2024 ×3, 2025) with disability-explicit purposes. A
     funder register is a genuine independent witness.
  2. *URLs* — ⛔ **FAIL.** I re-ran and extended the finder's probe. **Non-resolving:**
     `willowartscommunity.ca`, `willowarts.ca`, `www.willowartscommunity.com`, `willowcommunity.ca`
     (finder), and `www.willowartscommunity.org` (mine — zero-byte, no resolve). **Resolving but
     wrong body — two namesake traps, not one:**
     - `thewillow.ca` → 200, a **New Glasgow, Nova Scotia** apartment building (finder).
     - ⚠⚠ **`willowarts.org` → 200, 328,139 B, a live Squarespace site titled "Willow Arts"** —
       and it is **not this organisation.** Its strapline is *"Building Community & Celebrating
       Artistry with **Young People of All Abilities**"* (arts education for young artists), its
       leadership is *"based in **Brooklyn, New York**"*, its contact is `contact@willowarts.org`,
       and **nothing on the site mentions Niagara, Ontario, or mental illness / substance use.**
       This is the `viamonde.ca` shape the brief names: a plausible guessed domain serving a clean
       200 for a different body. **Do not store it.**
  3. *Catchment* — quoted from the funder only: *"for folks living with mental illness/substance use
     **in Niagara**"*, with the 2024 mural grant naming St. Catharines streets. PASS, funder-side.
  4. *In-population* — mental illness and substance use disorder, quoted verbatim from three
     separate NCF grant descriptions. PASS, funder-side.
  5. *Contact* — ⛔ **FAIL. None. No phone, no email, no address, from any source.**
  6. *Currency* — strong, funder-side: six grant years, most recent **2025**.
- **What moved:**
  - **The finder filed this honestly as short of the bar on tests 2 and 5 and wrote *"a verifier
    must find the domain before this ships."* I looked, and I did not find it — and I found a
    second namesake trap in the process.** The registry route the brief prescribes was also tried:
    `canadahelps.org/en/charities/willow-arts-community/` returned a **zero-byte body** — no
    CanadaHelps page under that slug.
  - **This is NOT a finding that the organisation is dead.** A 2025 grant is recent. The finding is
    that **it has no discoverable public door**, and `low` on a required item does not ship. Under
    the brief's rule, a row a family cannot act on is worse than no row.
  - ⭐ **What should happen instead:** the Niagara Community Foundation's grantee record is the only
    live handle. **Route this to the phone/registry ledger as "ask NCF for Willow Arts Community's
    current contact"**, and re-test if a first-party surface appears. Do not re-probe domains — five
    have now been probed and two are traps.
  - ⚠ **Disambiguation to preserve so nobody re-walks it:** this body is **not** *Willowbridge
    Community Services* (the Brant Family Counselling Centre, which `03_cmsm.md` carries and
    explicitly disambiguates), **not** `thewillow.ca` (Nova Scotia apartments), and **not**
    `willowarts.org` (Brooklyn, NY).
- **Catchment, per municipality:** claimed *"in Niagara"* by the funder; the only located evidence
  is **St. Catharines** street names in a 2024 mural grant. Unverifiable at municipality grain.
- **Dated facts:** most recent grant **2025**; no programme dates exist to carry.
- **If REJECT:** the evidence is the probe record — **five non-resolving domains, two resolving
  namesakes (one Nova Scotian, one American), one zero-byte registry lookup, and no phone, email or
  address in any source** — against a bar that requires every typed URL live and a verifiable
  contact.

---

### N143 Child Care Fee Subsidy ("Apply for Child Care Assistance", Niagara Region)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Niagara Region, Children's Services (the CMSM). Governmental. PASS.
  2. *URLs* — `/living/childcare/financial-assistance/default.aspx` **200, 24,635 B**; the apply
     link on the page is confirmed as **`https://www.missioninc.com/cso/niagara/en-ca/services`** —
     I extracted it from the page's own `href`, so the finder's "Mission Inc CSO portal, NOT OneHSN"
     claim is right. PASS.
  3. *Catchment* — verbatim: *"**Live in Niagara**."* All twelve. PASS.
  4. *In-population* — ⭐⭐ **the disability hook is a specific form with a specific professional
     gate, and this is the row's real content:** *"**Request for child care assistance medical
     referral form** must be completed by a medical or other relevant professional. It is important
     to note that for the purposes of this referral, **a determination about whether a person has a
     disability may only be made by a health practitioner whose profession is regulated under the
     Regulated Health Professions Act, 1991** and who is acting within the scope of his or her
     practice."* PASS.
  5. *Contact* — Region **905-980-6000 / 1-800-263-7215**, 1815 Sir Isaac Brock Way, Thorold L2V
     4T7; Children's Services via `/living/childcare/contact.aspx`. PASS.
  6. *Currency* — the CWELCC references and the live pre-approval pilot. PASS.
- **What moved:**
  - ⭐⭐ **THE PRE-APPROVAL PILOT IS INVITATION-ONLY AND THE REGISTER ROW PRESENTS IT AS A FEATURE.**
    Verbatim: *"Children's Services is piloting a new way to apply for child care fee subsidy.
    **Families who have received an invitation from Children's Services** can apply for
    pre-approval."* You cannot opt in. This is the same shape as the Waterloo defect the wave brief
    names — *"a benefit whose own page says 'the application process is by invitation only', carried
    as though you could apply."*
  - ⭐⭐ **The subsidy covers SEASONAL CAMPS, which no row in this batch says and which changes the
    answer to "how do I pay for summer?"** Verbatim: *"We provide child care assistance to help
    eligible families with the costs of licensed child care **and seasonal camps**."* Cross-links
    directly to N132 (YMCA), N036 (Lincoln) and N154 (CLWP/Welland).
  - ⭐⭐ **A second, stackable benefit on the same page:** *"Eligible families can claim **up to 75
    per cent of their eligible child care expenses**, including services provided by child care
    centres, homes **and camps**, with the **Ontario Childcare Tax Credit**."*
  - ⭐ **The employment/school test the register row omits entirely:** *"To apply, applicants must:
    Live in Niagara · **Have each parent / guardian either employed, in school or training, or
    participate in an employment or training activity through Ontario Works** · Have filed your most
    recent income tax return… · **Have a confirmed child care space**."* ⚠ **The last one is a
    chicken-and-egg: you must already have a space before you can apply for the subsidy that pays
    for it.**
  - ⭐ **Applying ≠ eligible:** *"**Applying does not confirm your eligibility for financial help.**"*
  - ⭐ **Ongoing obligations that can cost a family their subsidy, verbatim:** *"**Renew your Child
    Care Subsidy Agreement every year** with your Children's Services caseworker"* · *"Ensure your
    child attends the program every day they are scheduled… **Contact the Children's Services
    caseworker if your child is ill for three days or more**"* · *"**Give at least two weeks notice**
    to the child care program and Children's Services caseworker before withdrawing your child(ren)
    from care. **This is important to avoid costs being charged that cannot be covered by
    subsidy.**"* For a family with a medically fragile child, the three-day illness rule is the one
    to surface.
  - ⭐ **A third programme named on the page:** *"Apply for the **Canada Learning Bond**."*
  - **Documents:** most recent Notice of Assessment **or Canada Child Benefit for each parent**;
    work/school start date and type; the reason for needing care; child details and preferred
    start date. Then a **Parent Agreement and Responsibility form** to sign.
- **Catchment, per municipality:** **all twelve** (*"Live in Niagara"*) — the Region is the CMSM, so
  per the two-tier split this is Region-delivered everywhere including Wainfleet, West Lincoln and
  Pelham. No municipal variation. Office at 1815 Sir Isaac Brock Way, **Thorold**.
- **Dated facts:** none with an expiry; the pre-approval pilot is described as ongoing. Phrase it
  as *"currently piloting, by invitation only"* so it survives the pilot ending.

---

### N182 Brock Niagara Penguins
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — ⚠ **and the register's description of what it IS is wrong.** See below. It is real:
     a Brock University multisite, plus a partnership named by the Niagara Children's Centre.
     PASS on existence.
  2. *URLs* — ⚠ **`brocku.ca` is behind Cloudflare and yields to no shell client.** Plain curl:
     **403, 3,448 B**. A complete browser header set including `Sec-Fetch-*` and `sec-ch-ua`:
     **403, 3,656 B, "Just a moment…", `cloudflare` in the body** — the wave brief's prediction
     confirmed exactly ("the branded 403 yields to a complete browser header set; **Cloudflare
     yields to neither**"). **I drove a real browser** (Chrome MCP) and loaded `/programs/` and
     `/about/` in full. ⚠ **The policy manual PDF also 403s to curl (3,519 B of HTML at a `.pdf`
     URL)** — it is reachable only in a browser, and it remains **unopened**. PASS via browser.
  3. *Catchment* — St. Catharines (Brock University, 1812 Sir Isaac Brock Way); **no service area is
     published**. THIN.
  4. *In-population* — see the correction; the stated gate and the published note point different
     ways.
  5. *Contact* — **905-359-6283** (free trial booking). PASS.
  6. *Currency* — ⚠ **still MEDIUM.** I read both pages in a browser on 2026-08-22 and found **no
     2026-dated artifact** — no season dates, no schedule, no news item. The most recent dated thing
     is the **2021** transition into Brock Recreation. PASS, thin.
- **What moved:**
  - ⭐⭐ **THE REGISTER MISDESCRIBES THE ORGANISATION, and the About page states the correction:**
    register — *"a Brock-housed, **not-for-profit, volunteer-run organisation**"*. Brock's own
    history — *"**In 2021, the Brock Niagara Penguins transitioned to become a program within Brock
    Recreation (Brock Sport and Recreation)**, providing opportunities for Brock students and
    community members to be athletes on teams, to train, and to volunteer."* **It is a university
    programme, not an independent charity.** That changes who you contact, who is accountable, and
    whether it can be donated to as a charity.
  - ⭐⭐ **The "physical disability only" gate is softened by a note on the same page, and the
    register's ⚠⚠ warning needs it attached.** Eligibility: *"The Penguins offer both recreational
    and competitive parasport programs for athletes with a physical disability."* But immediately
    after the exclusions: *"**Note: Able-bodied players interested in playing are welcome, please
    discuss available space with the head coach. Siblings of swimmers can swim in the Brock Niagara
    Aquatics Olympic Way program or do swimming lessons at the same time.**"* And from About:
    *"…allows a place where **brothers and sisters, able-bodied or disabled, develop together**."*
    So: **the criteria say physical disability; the club says talk to the head coach.** Ship both —
    the register's version alone would turn away a family the club would take.
  - ⭐ **Two streams, with different age framings:** *"**Recreational Programs**: Tailored towards
    **children, youth and adults**…"* vs *"**Competitive Programs**: Tailored towards **youth and
    adult athletes**…"* The register row has no ages at all. Children have a recreational route.
  - ⭐ **Seven sports, six on the programs page and one only in the history:** Boccia (rec & comp) ·
    Handcycling (rec) · ParaSwim (rec & comp) · Sitting Volleyball (comp) · Wheelchair Basketball
    (rec & comp) · Wheelchair Racing (comp) · **and "More recently, the **Niagara Thunderblades Para
    Hockey** team has joined the Penguins, as the 'ice sport' for athletes."**
  - ⭐⭐ **Equipment is provided — a real cost fact the register does not have.** *"It was important
    that the athletes had access to the necessary equipment, to be successful **without having to
    purchase it themselves**"* — sport chairs, indoor sledges and a pool lift, bought with seed
    grants. For a family facing a $3,000 sport wheelchair, that is the answer.
  - ⭐ **The Niagara Children's Centre partnership is confirmed and dated:** *"The third sport was
    added in **2013**, when it was recognized that athletes who were unable to propel themselves in
    chair still deserved to be able to compete, and therefore **Paralympic boccia was developed, in
    partnership with the Niagara Children's Centre**."* Links this row to N147/N192/N193.
  - ⭐⭐ **THE REGISTER'S ParaSport Ontario INFERENCE IS NOT SUPPORTED — and I looked at the page the
    finder said to look at.** The finder wrote: *"⭐⭐ THIS ALMOST CERTAINLY ANSWERS AN OPEN LEAD…
    ~$759K OTF investment targeted at Niagara for parasport… I have NOT proven the money flowed
    here."* The About page's own funding history names **"seed grants from the Ronald McDonald
    Foundation, United Way and Canadian Paralympic Committee"** and **no ParaSport Ontario and no
    OTF anywhere.** **The inference is refuted by the club's own history page. Drop it**; the OTF
    lead in `06_snowball_subA_funders.md` remains open and unanswered.
  - **The support-ratio exclusion reads back verbatim, unaltered** — 4:1, personal attendant
    required for greater supervision, *"Toileting, changing, medication, transportation and other
    related personal care items are the responsibility of the athlete and not the coach or
    volunteer."* Same shape as BIAN's Oasis Clubhouse (N091) and YMCA Helping Hands (N132). Nothing
    refuted.
  - ⚠ **FEES REMAIN UNPUBLISHED** after reading `/programs/` and `/about/` in a browser. The policy
    manual (dated **2021**) is the likely home and is Cloudflare-gated to every non-browser client.
    → **phone ledger: what does a season cost? 905-359-6283.**
- **Catchment, per municipality:** based at **Brock University, St. Catharines**. **No service area
  is published on any page I read.** The register's *"Niagara-wide catchment as the region's only
  such club"* is an inference, not a source claim — carry it as *"the only parasport club in
  Niagara; it does not publish a service area, and all programmes run at Brock in St. Catharines"*,
  which is also the honest answer for a Wainfleet or West Lincoln family: **it is a drive.**
- **Dated facts:** the 2021 transition and the 2013 boccia partnership are historical and safe. **No
  season dates exist to carry.** The 2021 policy manual should be labelled by its date so its age is
  visible.

---

### N064 Emergency Dental and Dentures (Niagara Region)
- **VERDICT:** SHIP-WITH-CORRECTION — **the eligibility test the register row omits is the row**
- **Six tests:**
  1. *Entity* — Niagara Region, Discretionary Health Benefits programme. Governmental. PASS.
  2. *URLs* — `/social-services/discretionary-benefits/dental-and-dentures.aspx` **200, 11,686 B**.
     The register's observation about the mismatched `<title>` ("Emergency Assistance") stands.
     ⚠ **Neither fee schedule is linked from the page** — confirmed by reading it in full. PASS.
  3. *Catchment* — *"a **Niagara resident**"*. All twelve, Region-delivered. PASS.
  4. *In-population* — ⚠⚠ **see the correction. This is where the row is wrong-by-omission.**
  5. *Contact* — **905-641-9960 ext. 6056**, and the register is right that this differs from the
     silo's usual ext. 6072 — ⭐ **and I can now corroborate 6072 independently: the Region's own
     April 2023 Niagara Kids Benefit letter (see N037) gives "the Ontario Works Discretionary Team
     by calling 905-641-9960 ext. 6072."** Two extensions, two purposes, both real. PASS.
  6. *Currency* — live page. PASS.
- **What moved:**
  - ⭐⭐⭐ **TWO BENEFITS ON ONE PAGE WITH TWO DIFFERENT ELIGIBILITY TESTS, AND THE NARROWER ONE IS
    THE HEADLINE BENEFIT. The register row carries neither test.** Verbatim:
    - **Emergency dental:** *"You may be eligible for emergency dental services if you're a Niagara
      resident who is: **Receiving Ontario Works**, or **A dependent adult on the Ontario Disability
      Support Program**."*
    - **Dentures:** *"**Niagara residents receiving Ontario Works or Ontario Disability Support
      Program** may be eligible for denture services."*
    **For emergency dental, the ODSP route is only "a *dependent adult on* ODSP" — an adult
    dependant in an ODSP household, not the ODSP recipient. For dentures, ODSP recipients
    themselves qualify.** An ODSP recipient told "the Region gives you $400 of emergency dental" is
    being told something the page does not say. This is precisely the read-the-eligibility-prose
    failure the six-test bar exists to catch, and it is the most consequential correction on this
    row.
  - ⭐⭐ **THE CHILDREN'S ROUTE IS ON THE SAME PAGE AND THE REGISTER ROW IGNORES IT.** Verbatim:
    *"**Children and youth age 17 and under are eligible for assistance with dental services through
    Healthy Smiles Ontario.** Healthy Smiles Ontario is a government-funded dental program that will
    **automatically enrol** children in receipt of Ontario Works, Ontario Disability Support Program
    funds **or Temporary Care** and offers **free preventative, routine and emergency** dental
    services. **Low income families may apply online or by mail.** For more information, visit the
    Province of Ontario's dental care or call **1-844-296-6306**."* For a project serving families
    with disabled children, **this is the more important half of the page** — automatic enrolment,
    a wider benefit than the adult one, and a low-income route that does not require OW/ODSP.
  - ⭐ **The $400 cap is annual and schedule-bound:** *"a maximum of **$400** emergency dental
    services **per year** as outlined in the Niagara Region emergency adult dental fee schedule"* —
    and **the fee schedule is not published**, so what $400 actually buys is unknowable from the
    page. → phone ledger.
  - ⭐ **The provider drives the paperwork, and a caregiver should be told so:** *"you must make an
    appointment with the dentist or denturist of your choice"* · *"Niagara has provided dental and
    denturist providers an easy way to check client eligibility… through **Accerta's Eligibility
    Verification Portal**"* · *"the dentist or denturist must be **willing to agree to the terms and
    conditions**"* · *"**All denture services must first have a pre-determination form submitted and
    approved by Accerta.**"* ⚠ Note the second clause: **a dentist can decline to participate.**
- **Catchment, per municipality:** **all twelve** — Region-delivered discretionary benefit, no
  municipal variation.
- **Dated facts:** *"a maximum of $400… per year"* is a recurring annual cap, not a date. Safe.

---

### N110 The disability-hooked programmes (Niagara Regional Native Centre)
- **VERDICT:** SHIP-WITH-CORRECTION — **and the register has the WRONG ORGANISATION on the row**
- **Six tests:**
  1. *Entity* — ⚠⚠ **the register's rationale names "Fort Erie Native Friendship Centre — charity,
     an OFIFC member centre". The URL it carries, and the live page I loaded, are the NIAGARA
     REGIONAL NATIVE CENTRE.** `nrnc.ca/program-guide/` **200, 24,241 B**, `<title>` = *"Program
     Guide | **Niagara Regional Native Centre**"*. **FENFC and NRNC are two different OFIFC member
     centres in two different municipalities.** The register conflates them, and the provenance
     (`08_axes_subA_identity.md`) covered both. **This must be split before it ships.** PASS on NRNC
     as the real entity.
  2. *URLs* — `/program-guide/` **200**. The finder's second observation stands as reported:
     `nrnc.ca/programs/life-long-care-llcp/` **200 but a WordPress fatal error** — record as broken,
     not absent. PASS.
  3. *Catchment* — ⭐ **and the register does not say where NRNC IS.** Its own footer: **382 Airport
     Road, Niagara-on-the-Lake, ON L0S 1J0 · Phone 905-688-6484 · Fax 905-688-4033**, with a second
     site — the literacy programme is *"Located in our **St. Catharines office**."* **The main
     centre is in Niagara-on-the-Lake**, which the register's route field (correct number, no place)
     conceals. PASS.
  4. *In-population* — ⭐ **the disability hook is real and I found it verbatim in Akwe:go:** *"The
     program supports individualized goals to enhance the child's area of need; supporting social
     skills, educational intervention, **individuals with disabilities**, violence prevention,
     children in care or at risk of being in the care of children's aid society, 2SLGBTQ+ supports,
     and positive nutrition and physical practices."* Serves Indigenous children. PASS.
  5. *Contact* — **905-688-6484**, 382 Airport Road, NOTL. PASS.
  6. *Currency* — live guide; the Unity Team partnership described in the present tense. PASS.
- **What moved:**
  - ⭐⭐⭐ **The org attribution (above). Splitting FENFC from NRNC is the single most important thing
    to do to this row.**
  - ⭐⭐ **THE ODROHYAGEWEH CONFLICT IS STILL LIVE AND I CANNOT RESOLVE IT — both sides, quoted.**
    NRNC's own programme guide, read 2026-08-22: *"**Odrohyageweh 'Clear Skies' EarlyON – Ages 0-6**
    … The EarlyON Program is a way to support families in celebrating and honouring their children
    up to 6 years of age with holistic support… **Drop-in welcome.**"* Against
    `03_cmsm_sub2_children_ltc.md`'s record of the Region's EarlyON table marking it **"temporarily
    closed."** The agency says open; the Region says closed. **Ship both sides and a phone
    instruction — do not pick.** → phone ledger, high priority: a family with a 3-year-old could
    drive to NOTL to a closed door.
  - ⭐ **Akwe:go's Student Nutrition Program component confirmed verbatim:** *"An added component is
    the **Student Nutrition Program (SNP)** which seeks to improve the ability of children and youth
    to concentrate and succeed… by providing healthy meals and snacks."*
  - ⭐ **Two separate child mental-health programmes with different age bands, confirmed — do not
    merge them:** **Ganigohi:yo "The Good Mind"** — *"voluntary holistic healing, therapeutic
    counselling, early intervention, crisis intervention… family support, **plans of care**,
    referrals, advocacy, and **one-to-one mental health support**"* — and **Indigenous Child & Youth
    Mental Health (ICYMH), Ages 7-15** — *"culture-based programs and services to children and youth
    struggling with **mental health and addictions** challenges… anger management, grief support,
    bullying, parenting and peer support, advocacy, Indigenous dispute resolution."*
    ⚠ **The live guide gives an age band for ICYMH (7-15) but NOT for Ganigohi:yo** — the register's
    "Ages 7–17" for Ganigohi:yo is **not on the page I read.** Do not carry it without a source.
  - ⭐⭐ **Mijua'ji'j Indigenous Healthy Babies, Healthy Children – Ages 0-6, confirmed verbatim** —
    *"combines traditional and mainstream programs and services such as: **home visits, crisis
    intervention, parenting strategies, and community referrals**, to best support the healthy child
    development of Indigenous families."* The register flags that *"Healthy Babies" has ZERO hits
    across all 20 prior Niagara finder files*; it is the Indigenous stream of a provincial 0–6
    home-visiting programme and is a genuine Layer 1 gap.
  - ⭐ **The Unity Team confirmed verbatim, and it names a fourth Indigenous body:** *"The Unity Team
    is a unique partnership between **FACS Niagara, Niagara Chapter Native Women, Fort Erie
    Friendship Centre and Niagara Regional Native Centre**"* — with four published objectives
    including *"Redirect child welfare referrals to local Indigenous-based community service
    providers"* and *"Increase Indigenous-specific residential care options (foster homes and
    kinship care)."* **Niagara Chapter Native Women appears in no finder file** — flagged.
  - ⭐ **Three further programmes on the live guide that the register does not list:** **Abinoojii
    (CAP-C)** — community-based culturally relevant programmes for Indigenous children · **Healthy
    Living Kids** — sport/physical recreation participation · **Wasa-Nabin** — self-development for
    Indigenous at-risk youth · **Health Outreach** — *"advocacy and support to ensure that the health
    needs of our community are met… one-on-one basis or in a group setting."*
  - ⚠ **The literacy programme's inclusivity note is worth keeping:** *"Indigenous and
    **non-Indigenous are welcome**"* — the only programme on the guide that says so; everything else
    is for Indigenous people.
  - **Costs are published nowhere on the guide.** Ship thin on cost across all NRNC programmes.
- **Catchment, per municipality:** the centre is at **382 Airport Road, Niagara-on-the-Lake**, with
  a **St. Catharines** office. Services flow **by Indigenous identity, not by municipality** —
  *"we strive to serve all Indigenous Peoples of Turtle Island including First Nations, Inuit, and
  Metis"* — so no municipality is excluded, but **every family travels to NOTL or St. Catharines.**
  For a Fort Erie family, FENFC is the closer centre; that is the other half of the split.
- **Dated facts:** the Odrohyageweh open-vs-closed conflict is the live one and must be phrased as
  *"as of 22 August 2026 NRNC's own programme guide lists it as running with drop-in welcome, while
  the Region's EarlyON table records it as temporarily closed — call 905-688-6484 before you go."*

---

### N140 Niagara Renovates Program for Homeowners (repairs and accessibility)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Niagara Region, Housing Services. Governmental. ⚠ **Note against the addendum:
     `nrh.ca` (Niagara Regional Housing) now redirects to niagararegion.ca — NRH has been absorbed —
     and this programme is served from `niagararegion.ca`, which is the correct post-absorption
     host. No repoint needed on this row.** PASS.
  2. *URLs* — `/government/incentive-programs/affordable-housing/renovations.aspx` **200, 18,495 B**.
     PASS.
  3. *Catchment* — ⭐ **all twelve municipalities named, with a per-municipality dollar threshold —
     the only such table in the Niagara pool.** PASS.
  4. *In-population* — the accessibility limb: *"Permanent modifications to **increase accessibility
     for the occupant**"*, plus *"**Remove physical barriers and safety risks**"* and *"Improve daily
     living within the home."* PASS.
  5. *Contact* — **905-980-6000 ext. 3954**, plus an *"Email Niagara Renovates Program"* link. PASS.
  6. *Currency* — the closure notice is itself the currency artifact. PASS.
- **What moved:**
  - ⭐⭐ **THE FORGIVABLE LOAN BECOMES REPAYABLE IF YOU MOVE, and the register row does not say so.**
    Verbatim: *"Funding is provided as a fully forgivable loan, which is written off at an equal
    rate over a 10 year period. **The loan is not repaid if the homeowners remain as owners and live
    in the home during the 10 year forgivable period.**" **Read the contrapositive: sell, move, or
    stop living there inside ten years and the unforgiven balance comes back.** Same shape as the
    tax-deferral repayment trigger at N034 — and the two programmes are stackable, so a family could
    be carrying both.
  - ⭐⭐ **One application per household, ever, and two disqualifying prior grants — none of this is
    in the register row:** *"**Households are allowed one application under the Niagara Renovates
    Program.**"* and *"Homeowners **cannot** apply for this program if they have previously received
    funding from: **Canadian Housing Mortgage Corporation (until 10 year forgivable period ends)** ·
    **Niagara Renovates Program (until the 10 year forgivable period ends)**."*
  - ⭐ **The work itself is constrained:** *"All repair work must: **Include energy-saving products,
    where possible** · **Be permanent improvements** · Remove physical barriers and safety risks ·
    Improve daily living within the home."* **"Permanent" rules out portable equipment** — a family
    hoping to fund a portable ramp (see N072) is in the wrong programme.
  - **The asset and lien tests confirmed verbatim:** *"**Not have assets over $40,000**"* and *"Have
    **no liens or charges (except a first mortgage)** registered against the property."*
  - **Income limits confirmed** ($56,000 / $65,500 / $71,000 / $83,500 by bedrooms) and the
    per-municipality MLS table confirmed on the live page (spot-checked: Fort Erie $569,358, Welland
    $568,461). ⭐ **And the register's own observation is now load-bearing: this table names all
    twelve INCLUDING THOROLD at $689,935, while the Region's tax-deferral form names only eleven and
    drops Thorold (N217).** Two Regional documents, two different municipality lists — that is the
    evidence that Thorold's absence at N217 is a publication defect, not an exclusion.
  - **The $5,000 accessibility carve-out confirmed verbatim** — *"The maximum loan amount includes a
    portion for accessibility repairs, if required, of **up to $5,000 that does not need to be
    repaid**."* ⚠ **And the overall maximum loan amount is still NOT published** after reading the
    whole page. → phone ledger: ext. 3954.
  - ⚠ **NCIL's advocacy service (N201) names this programme by name** — *"Housing services… **referrals
    to Niagara Renovates Program**"* — and the **Wainfleet Age-Friendly page (N044) lists it too.**
    Three rows in this batch point at it; it is a hub row.
- **Catchment, per municipality:** **all twelve, each with its own MLS ceiling** — Fort Erie
  $569,358 · Grimsby $856,692 · Lincoln $766,788 · Niagara-on-the-Lake $1,239,504 · Niagara Falls
  $679,086 · Pelham $922,185 · Port Colborne $597,898 · St. Catharines $639,258 · Thorold $689,935 ·
  Wainfleet $597,898 · Welland $568,461 · West Lincoln $826,500. **This is the best per-municipality
  data in the whole batch and it must ship as a table, not as a regional average.** Note Wainfleet
  and Port Colborne share a figure.
- **Dated facts:** ⚠⚠ **the programme is CLOSED right now and the register row states it in a form
  that will go stale.** Live page, verbatim: *"**This program is closed for 2026. Applications will
  reopen in 2027.**"* Write it as *"as of 22 August 2026 the Region states the programme is closed
  for 2026 and that applications will reopen in 2027 — check `niagararegion.ca` before applying"*,
  which reads true both now and after it reopens. **Do not write "the programme is closed"
  unqualified**, and do not drop the reopening.

---
