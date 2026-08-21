# Waterloo — modality 08_axes — the eighteen standing category axes

STATUS: IN PROGRESS (started 2026-08-21). Parent agent model: **Opus** (claude-opus-5).
Sub-agents: 2, one level deep, both **Opus**, declared in `08_axes_hunt.md`.

Axis split (three ways):
- **PARENT (this file):** Indigenous · Francophone · Sexuality & relationships · Justice
  involvement · Emergency-services registries · Military-family/MFRC (+ the area's Old Order
  Mennonite axis).
- **SUB-AGENT A** (`08_axes_subA.md`): EarlyON specialized developmental streams ·
  fee-for-service agency layer · condition associations · home-delivered meals · DTC/RDSP help ·
  food security with a disability hook.
- **SUB-AGENT B** (`08_axes_subB.md`): SEAC rosters · volunteer transport · adapted sport and
  recreation · hospice-palliative under 65 · service-dog organisations · institutions as
  provider surfaces.

(candidates appended below as they are confirmed)

---

# AXIS 1 — INDIGENOUS-SPECIFIC SERVICES

## ⭐⭐ Southwestern Ontario Aboriginal Health Access Centre (SOAHAC) — Waterloo Wellington site, CAMBRIDGE
**THE BEST FIND IN MY SET. An Aboriginal Health Access Centre with a PHYSICAL CLINIC INSIDE
WATERLOO REGION, and nobody in this sweep had found it.** Zero hits in `data/` and zero hits
across all 24 existing pool files (`grep -il soahac notes/w1_pool/waterloo/findings/*.md` → empty).

- **What it is:** an Indigenous-governed Aboriginal Health Access Centre running a primary-care
  clinic in Cambridge, whose service list includes **Jordan's Principle navigation** and
  **Fetal Alcohol Spectrum Disorder services**.
- **Who runs it:** Southwestern Ontario Aboriginal Health Access Centre — Indigenous non-profit
  health organisation (AHAC tier; provincially funded, Indigenous-governed).
- **Which municipality:** **Cambridge** (the clinic). Catchment covers the whole region + Wellington.
- **Catchment, in the source's words:** "Our offices in Cambridge are located at 745 Coronation
  Blvd, Unit #102… In addition to Waterloo Wellington, we offer outreach services to the
  surrounding communities of Six Nations of the Grand River and Mississauguas of the Credit
  First Nation."
- **Disability hook:** the Waterloo Wellington location page lists, verbatim, under "Services
  provided at this location include:" — "Child & Youth Outreach · Diabetes Education · **Fetal
  Alcohol Spectrum Disorder Services** · Mental Health & Addiction Services · Primary Care ·
  Tele-Mental Health for Children and Youth · Traditional Healing · **Jordan's Principle** ·
  Indigenous Midwifery & Women's Health Promotion."
- **Ages:** FASD service — "First Nations, Inuit and Métis people **of all ages, from infant to
  adult**". Jordan's Principle — First Nations children (under 18).
- **Cost / value:** no fee stated. Jordan's Principle is the funding instrument itself.
- **How to apply:** eligibility is by lineage, and this is a REAL GATE a caregiver must know
  about: "You will be asked for **proof of lineage** in order to be eligible for our services.
  This can be a status card, proof of Métis registration, or a letter from the community that you
  are affiliated with." Partial escape hatch, quoted: "Some groups and events are open to any
  community member and do not require you to be registered as a SOAHAC client."
- **URLs:** `https://www.soahac.on.ca/locations/waterloo-wellington` LOADED-OK (200, 11,171 b) ·
  `https://www.soahac.on.ca/services` LOADED-OK (200, 9,174 b) ·
  `https://www.soahac.on.ca/locations` LOADED-OK (200, 8,359 b) ·
  `https://www.soahac.on.ca/contact` LOADED-OK (200, 8,845 b).
  ⚠ `https://www.soahac.on.ca/waterloo-wellington` (no `/locations/` segment) **404s** —
  the slug list came off the `/locations` page's own `href` set, not from a guess.
  ⚠ `https://www.soahac.on.ca/sitemap.xml` returns **EMPTY** (Webflow site) — the href scrape is
  the enumeration method here.
- **Contact:** 745 Coronation Blvd, Unit #102, Cambridge, Ontario N1R 7R1 · Tel **226-476-3672** ·
  Fax 519-623-2929 · Mon–Fri 8:30 a.m.–4:30 p.m. Org toll-free **1-877-454-0753**,
  info@soahac.on.ca. All from the location and contact pages named above.
- **Currency evidence:** the location page publishes current hours, a distinct local phone number
  and a street address next to a named landmark ("just past Cambridge Memorial Hospital on the
  other side of the road"), and the FASD page carries a forward-looking expansion statement —
  i.e. the site is being maintained, not parked.
- **Confidence:** **high** on the clinic, the address and the Jordan's Principle availability.
- **Modality + provenance:** axis sweep. Reached by enumerating the OFIFC friendship-centre
  register (below), which returned NOTHING in Waterloo — then testing the Aboriginal Health
  Access Centre layer instead, which the friendship-centre framing of this axis would have missed.
- **Already carried?** `grep -i "soahac\|Aboriginal Health Access\|Southwest.*Aboriginal"
  data/local_resources.csv data/programs.csv` → **0 hits. NEW.**

### ⭐ Jordan's Principle navigation and purchasing — SOAHAC, available at Waterloo Wellington
Treat as its own row: it is a FUNDING route, not a clinic service, and it is the single most
material disability-money instrument for a First Nations child in this region.
- **Disability hook, quoted:** "Jordan's Principle is a child-first and needs-based principle…
  It holds that First Nations children with status, entitled to status, recognized by their band,
  or have at least one parent/guardian with status should not be denied access to public services
  while governments fight over who should pay. **In order to ensure substantive equality, this can
  also include services that are not ordinarily available to other children.**"
- **What SOAHAC actually does** (this is the part families do not know), quoted: "This could
  include help filling out an application, assistance in obtaining documentation, referrals and
  support letters, and support navigating the Jordan's Principle process… **SOAHAC also has a
  contribution agreement with Indigenous Services Canada to be able to efficiently set up services
  or purchase products on behalf of your family once the application is approved.**"
- **Catchment, quoted:** "SOAHAC has partnered with Indigenous Services Canada to offer
  professional navigation and family support with Jordan's Principle applications and systems to
  families in **Southwest Ontario**… Jordan's Principle Location Availability: **London ·
  Waterloo Wellington · Owen Sound · Windsor**."
- **Contact:** JordansPrinciple@soahac.on.ca (from the service page).
- **URL:** `https://www.soahac.on.ca/services/jordans-principle` LOADED-OK (200, 10,188 b).
- **Confidence:** **high** — Waterloo Wellington is named explicitly in the availability list.
- **Already carried?** `grep -i "Jordan" data/*.csv` — see the check logged in the hunt record.

### ⚠ A CONTRADICTION INSIDE SOAHAC'S OWN SITE — do not tell a Cambridge family FASD is running
The two pages disagree, and both are live:
- `/locations/waterloo-wellington` lists "**Fetal Alcohol Spectrum Disorder Services**" under
  "Services provided at this location include".
- `/services/fetal-alcohol-spectrum-disorder-services` says the opposite: "**Plans are underway
  to expand FASD services to Windsor and Waterloo Wellington (Cambridge) sites**", and its own
  "Location Availability" block lists only **Chippewa of the Thames · London · Owen Sound**.
**Waterloo Wellington is NOT in the FASD availability list.** Write the row as "FASD assessment
and diagnosis is a SOAHAC programme, expansion to the Cambridge site is announced but not
confirmed live — call 226-476-3672 to confirm" and never as a live local service. Referral route
as published: FASD@soahac.on.ca. This is exactly the finder brief's "a page that exists is not
evidence that a program runs" trap, firing on a first-party site.
