# Ottawa — pass 2, gap-fill (modality `11_pass2_gapfill`)

**Model: Opus. Started 2026-08-21.** Register `ottawa_pool.csv` (396 rows, O001–O396) read
first; anything already in it is NOT reported as new.

_(in progress — this file is written early and re-saved as the sweep runs)_

## NEW candidates

### Nepean, Rideau and Osgoode Community Resource Centre (NROCRC)
- **What it is:** A City-funded community resource centre for Ottawa's south-west and rural south, whose adult team does free ODSP/OW/housing/legal systems navigation with no referral.
- **Who runs it:** Nepean, Rideau and Osgoode Community Resource Centre — charity, City-funded (Community Funding Framework Sustainability Fund)
- **Which municipality:** City of Ottawa (single-tier)
- **Catchment:** in its own words — "**Residents of Wards 3, 5, 8, 9, 20, and 21 are welcome**" (Adult page); the Seniors page says "residents of **Nepean, Rideau, and Osgoode**"
- **Disability hook:** "Our team can help you access **Ontario Works, ODSP**, housing supports, employment programs, healthcare, and legal aid connections — at no cost, no referral needed." Seniors page adds "Home care and personal support … Income benefits … **Respite support for caregivers** … Community transportation".
- **Ages:** Adult page not age-gated ("Programs & Support for Adults"). Seniors stream is "Seniors 55+" — **55, not 65**, so 55–65 is IN the 0–65 band.
- **Cost / value:** "All services are free and confidential." $864,817 in 2022 Sustainability Funding.
- **How to apply:** Call 613-596-5626 or email; drop-in/appointment; no referral.
- **URLs:** `https://nrocrc.org/` (403 + Cloudflare "Just a moment…" to curl with a browser UA — **LOADED-OK in a real browser**); `/adult/` LOADED-OK; `/seniors-services/` LOADED-OK; `/wrap-around-support/` LOADED-OK; `wp-json/wp/v2/pages?per_page=100` **26 pages enumerated** — but only same-origin from inside the browser, the shell 403s (the WAF filters on client fingerprint, not path)
- **Contact:** 613-596-5626 (City's own CRC partner table AND the org's own Adult page — two independent sources)
- **Currency evidence:** `wp-json` `modified` dates — About Us and Leadership **2026-08-14**, most pages **2026-07-31**; plus the City's live partner table.
- **Confidence:** high that the body exists, is City-funded and is missing; **medium** that it merits a program row rather than a resource row — the ODSP mention is a navigation service, not an eligibility gate.
- **Modality + provenance:** the CFF recipient PDF (row 54, "Nepean Community Support Services", $864,817) → the City's own "Community resource centres and social services" partner table → own site.
- **Already carried?** `grep -i nepean data/local_resources.csv data/programs.csv` → **0 hits**. Register: 0 hits as an organisation (the five "Nepean" strings are Nepean Sailing Club, a City-LTC-home address, an ADP vendor city value, and WOCRC's Snow Go zoning).

### Lowertown Community Resource Centre / Centre de ressources communautaires de la Basse-Ville (CRCBV)
- **What it is:** A francophone-led community resource centre in Lowertown with a social-support team that does needs assessment, crisis intervention and accompaniment into social services.
- **Who runs it:** CRCBV — charity, City-funded (4th-largest CFF Sustainability recipient at **$1,214,248**)
- **Which municipality:** City of Ottawa
- **Catchment:** its own words — "les résident.es de la **Basse-Ville**"
- **Disability hook:** **NONE FOUND, and this is the finding.** The services page's own eligibility prose reads "…défis liés au logement, aux finances, à l'insécurité alimentaire, à la **santé physique et mentale**, à l'usage des substances" and "Orientation vers des programmes, des services et des professionnels **adaptés**" — a generic navigation door, not a disability gate.
- **Ages:** not stated
- **Cost / value:** free; three intake routes (email, appointment, walk-in)
- **How to apply:** `soutiensocial@crcbv.ca` or 613-789-3930
- **URLs:** `https://crcbv.ca/` LOADED-OK (200, 115,627 b, plain curl — no block); `crcbv.ca/wp-json/wp/v2/pages?per_page=100` LOADED-OK, **all 56 pages enumerated**; `/services/soutien-et-services-aux-residents/` LOADED-OK (200, 110,911 b, quoted above); `/services/` **302** (redirect, not a 404)
- **Contact:** 613-789-3930 (City partner table); `soutiensocial@crcbv.ca` (own page)
- **Currency evidence:** `wp-json` `modified` — home and Organisation **2026-08-18**, services page **2026-02-18**
- **Confidence:** high — the org, the funding and the absence of a disability hook are all first-party
- **Disposition I'd propose:** **routing knowledge, not a row** — but recorded because a verifier would otherwise spend the same hour I did. The 56-page enumeration is the verified absence.
- **Already carried?** `grep -i 'Basse-Ville\|Lowertown'` → **0 hits** in the register, **0** in `data/`.

### OCAPDD — People Offering Dumpster Diversion (PODD)
- **What it is:** A federal-government contract that employs adults with developmental disabilities diverting office surplus from landfill.
- **Who runs it:** OCAPDD / Open Hands (charity), under its Employment Services line
- **Which municipality:** City of Ottawa
- **Catchment:** OCAPDD's stated service area, "Ottawa (City of) and Cornwall"
- **Disability hook:** quoted — "This contract with **Public Services and Procurement Canada** provides employment to a number of **people with developmental disabilities** who successfully divert over 95% of left over office items away from dumpsters."
- **Ages:** adults (OCAPDD's adult services); not separately stated
- **Cost / value:** paid employment; MCCSS-funded service ("The Ministry of Children, Community and Social Services fund our employment services")
- **How to apply:** "Access to our services are made by **referrals by Developmental Services Ontario**" — i.e. via DSOER
- **URLs:** `https://ocapdd.on.ca/?ID=61&Language=ENG` LOADED-OK; parent `?ID=59` (Employment Services) LOADED-OK
- **Contact:** 613-569-8993; 229 Colonnade Road South, Ottawa ON K2E 7K3 (first-party, `?ID=5`)
- **Currency evidence:** live on the current site 2026-08-21; DSO-referral routing consistent with `?ID=58`
- **Confidence:** high on existence and the hook; medium that it is currently accepting placements (no dated artifact)
- **Already carried?** `grep -i PODD` → **0** in the register, **0** in `data/`.

### OCAPDD — Horticultural Plant Maintenance Program
- **What it is:** Community-based paid work maintaining tropical plants in Ottawa offices, plus recyclable pick-up and sorting in federal buildings.
- **Who runs it:** OCAPDD / Open Hands, Employment Services line
- **Catchment:** "various locations throughout the **Ottawa area**" plus "several government buildings in **Tunney's Pasture**"
- **Disability hook:** sits under Employment Services, whose own page states MCCSS funding and DSO referral — the whole line is developmental-disability-gated by OCAPDD's eligibility rule ("must have a developmental disability and be residents of the Province of Ontario", `?ID=58`)
- **Ages:** adults · **Cost:** paid, full and part time
- **How to apply:** DSO referral
- **URLs:** `https://ocapdd.on.ca/?ID=62&Language=ENG` LOADED-OK
- **Confidence:** high on existence; medium on currency
- **Already carried?** `grep -i "Plant Maintenance"` → **0** register, **0** `data/`.

### OCAPDD — The Rec Hub (171 Donald Street)
- **What it is:** A half-day leisure/recreation/learning centre — the fourth OCAPDD recreation site, and the only one gated to OCAPDD residents.
- **Disability hook + the gate:** quoted — "The Rec Hub offers half day sessions **to people living in OCAPDD residential programs**." That restriction is the finding: a family not already in OCAPDD housing cannot use it, unlike Loeb, CTC and Silver Spring Studio.
- **What's offered:** "Baking, Spa, Crafts, Board games, **Snoezelen**, Gym, Cooking…"
- **URLs:** `https://ocapdd.on.ca/?ID=41&Language=ENG` LOADED-OK
- **Confidence:** high · **Already carried?** `grep -i "Rec Hub"` → **0** register, **0** `data/`.

### OCAPDD — Passport-purchasable Silver Spring Studio sessions, with a named human door
- **What it is:** OCAPDD sells day-programme sessions that a family can buy **with Passport funds**, and publishes a named staff contact for arranging it.
- **Disability hook / route:** quoted — "You can use your **Passport funds** to purchase sessions at the Silver Spring Studio… For more information please contact **Sarah Rado, Service Development Consultant at 613-404-9394**."
- **Cost:** fee-for-service or Passport; Studio "started in **July 2022**"; booking via **MyCommunityHub**
- **URLs:** `?ID=66` (Passport Services/Fee for service) LOADED-OK; `?ID=38` (Silver Spring Studio) LOADED-OK
- **Why it matters:** this is the operational layer the depth rubric keeps asking for — a *named person and direct line* for converting Passport dollars into a real placement, not a general switchboard.
- **Confidence:** high (first-party, both pages) · **Already carried?** the register holds OCAPDD (O088/O169/O348) but `grep -i MyCommunityHub` → **0** register; the Passport-purchase route and Sarah Rado's line are not in it.

### John Howard Society of Ottawa — Community Employment Resource Centre (CERC)
- **What it is:** A 30-year-old employment-services centre run by John Howard Society of Ottawa, contracted into the Employment Ontario / IESD system by Ottawa's Service System Manager.
- **Who runs it:** John Howard Society of Ottawa (charity), under contract to WCG (EO Service System Manager for Ottawa, register O164)
- **Which municipality:** City of Ottawa
- **Catchment:** SSM list's own words — "providing high quality employment services to the **Ottawa community**"
- **Disability hook:** **NOT ESTABLISHED, and I am saying so rather than inferring it.** The SSM listing carries no disability language. The reason it is worth a verifier's call anyway: the SSM contracts it alongside the named disability-stream providers, JHS Ottawa's clientele is justice-involved (register O339 Court & Detention reintegration, O137 Red Maple / Justice Transition Home), and the register's whole Axis 6 justice section is a stub (O395). A justice-and-disability employment door is precisely the intersection this area is thinnest on.
- **URLs:** `https://eoworks.ca/about-us/service-providers/` LOADED-OK (200, 62,150 b, plain curl); `https://johnhoward.on.ca/ottawa/` (listed, **not loaded this pass**)
- **Contact:** info@cercottawa.ca (from the SSM list)
- **Currency evidence:** presence on the Service System Manager's current provider list; **registry-grade — STRONG for existence and catchment, WEAK for currency**
- **Confidence:** medium on existence and contract; **low** on in-scope disability relevance
- **Already carried?** `grep -i 'CERC\|Community Employment Resource Centre'` → **0** register, **0** `data/`. (Register holds John Howard Society twice, neither as CERC.)

---

## What this pass did NOT settle

- **The 116 new organisations at `search.scsonline.ca`** — the index is verified real (browser),
  its taxonomy is curl-enumerable, but the results layer is JS-only and I could not reproduce the
  count. **Highest-value open item in the area.** See the hunt record.
- **JFS Kosher Meals on Wheels (O301)** — sub-agent B established the page carries **no
  eligibility clause at all**, so the register's disability hook is uncorroborated *in either
  direction*. Not provably 65+-only, not provably in scope. It needs a phone call (Gilda Cohen,
  613-608-9891) or a read of the `KMOW.png` graphic and two KMOW PDFs. **I did not phone and did
  not open the graphic.**
- **`accesscss.ca`** — register row **O256**, a `LEAD` never independently loaded. Sub-agent B
  independently re-surfaced it as a shared multi-agency **central intake for Ottawa Community
  Support Services** (Glebe Centre routes three programmes to it; SEOCHC publishes it as an
  intake line, 1-844-726-5115). Two finders arriving at it separately raises its priority; still
  not loaded.
- **The Barrhaven Family Resource Centre, Centre communautaire Franc-Ouest, Parents for
  Diversity, and the Childcare Providers Resource Network** — four more bodies on the City's own
  CRC table absent from the register, none swept to own-site depth by me.
- **Whether O. Reg. 398/93's Ottawa items beyond item 7 change any carried row** — I enumerated
  the Ottawa-area items but only adjudicated Andrew Fleck.
