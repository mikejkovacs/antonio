# York W0P2 — FINDER 11: AXES A3 (community-support transportation) · A4 (adapted sport /
# therapeutic recreation charities) · A5 (hospice / palliative / bereavement, under-65 relevance)

STATUS: IN PROGRESS (started 2026-08-19). Written early and re-saved as I go.

---

# AXIS A3 — VOLUNTEER / COMMUNITY-SUPPORT TRANSPORTATION

### A3-1 ⭐ Routes Connecting Communities Inc. — volunteer + accessible-van transportation (CRITIC'S F1, GAP CLOSED)
- **What it is:** a York Region not-for-profit charity running door-to-curb volunteer-driver
  transportation, a staff-driven wheelchair-accessible van, a wheelchair-accessible 20-seat
  community bus (Quest Bus), food delivery, friendly calls and pen pals.
- **Who runs it:** Routes Connecting Communities Inc. — registered charity **888551868RR0001**
  (published in its own site footer); tier = charity; York Region CIF-funded.
- **Catchment (source's words):** *"We only serve residents living in York Region"* (2026 Client
  Handbook, "Eligibility *Updated 2026"). Destinations: *"Rides may be provided to destinations both
  within and outside of York Region"*, capped at **160 km round trip**; the fee table tops out at
  "Up to 160km". Toronto hospital runs are explicitly contemplated (a parking-fee clause names
  Michael Garron, Women's College and North York General).
- **Disability hook — QUOTED, and it is an OR-gate, not an age gate:**
  > *"We only serve residents living in York Region who face a social, mental, physical or financial
  > barrier, which makes it difficult to use taxis or other publicly funded transportation services.
  > Must be at least one of the following: o 55+ years old · o Living in a group home, domiciliary or
  > housing with support · o **Living with a physical disability or mental health condition** ·
  > o Income at or below the most recent Low-Income Measure (LIM) for your family size…"*
  (2026 Client Handbook p.4, "Eligibility *Updated 2026")
- **Ages:** ⚠ **CORRECTION TO THE CRITIC'S F1 BLOCK.** The critic wrote *"no age restriction
  stated"* from the website's summary prose. The Handbook is more precise and more useful: age is
  **one of four alternative qualifying limbs**, and the **disability limb and the group-home limb
  carry NO age floor at all**. So an 18-year-old with a physical disability or a mental health
  condition qualifies on the disability limb alone — this is **not** a seniors program with a
  disability footnote. Under-65 IN SCOPE, on the source's own words.
- **Cost / value (GAP CLOSED — the fee schedule is a PNG on /transportation, invisible to text
  extraction; I downloaded and read it):** flat fare by **round-trip mileage**, "NEWFEES2026":
  **20km $17 · 30km $23 · 40km $29 · 50km $35 · 60km $41 · 70km $47 · 80km $53 · 90km $59 ·
  100km $65 · 110km $71 · 120km $77 · 130km $83 · 140km $89 · 150km $95 · 160km $101.**
  All rates *"include a return trip and up to a two-hour wait at your destination"*.
  **Accessible van: a $10 flat surcharge on top** (*"clients requiring the staff-operated accessible
  van will incur an accessible van flat fee for $10"*). Additional stops **$2 each, max 2**.
  *"One-Way trips are billed at 2-way distance as the drivers must return home."* Appointments over
  two hours *"incur a double fare (less the admin fee)"*. Late cancellation (after 4 PM the business
  day prior) or no-show = **100% of the fare**, and *"You will not be able to request any rides until
  the fee is paid."*
- **Payment routes — the operationally important one for our families:**
  > *"Cash: You pay the driver directly at the beginning of the ride. **Invoiced: We can invoice a
  > third-party organization (ODSP, OPGT, etc.)** Part-Subsidized: You pay a discounted rate for your
  > transportation, if you qualify."*
  Plus a **Fee Subsidy Assistance Program**: *"We provide fee subsidy assistance to clients who are in
  financial need and meet our eligibility. You will need to complete an application with staff."*
  (amount/threshold not published → phone).
- **How to apply (GAP CLOSED):** **no referral needed** — *"An intake is required to access our
  services… **No referral is needed**, start the process on our website: www.routescc.org/intake"*;
  intake meeting by phone or in person **within five business days**. Then ride requests: *"submit all
  ride requests by the end of the day on Wednesday of the week prior to your ride, as dispatching for
  the following week occurs on Thursday"* — i.e. **up to ~8 days' lead time**; late requests best-effort.
  Book by phone **905-722-4616 x 1** or at `/book` (Jotform fallback published).
- **Service limits a caregiver must know:** **curb-to-curb only** — *"Drivers will not be expected to
  provide any level of physical assistance, enter homes and apartment buildings… If you require greater
  support, you are responsible for bringing a support person, worker, or caregiver. If you require
  assistance beyond curb-to-curb service and do not have a support person to help, **the driver has the
  right to refuse your ride**."* Accessible van: *"we are unable to accommodate bariatric individuals
  or those using wheelchairs wider than **28 inches**"*, and there is **exactly one van**
  (*"We have 1 (one) accessible van"*). Rides *"are not guaranteed"*; lifesaving medical treatment and
  specialist appointments are prioritised.
- **URLs (all curl + browser-UA; ⚠ the critic's `https`→`http` 301 note did NOT reproduce for me —
  `https://www.routescc.org/` resolved 200 directly today):**
  - `https://www.routescc.org/` — LOADED-OK (200, 187 KB)
  - `https://www.routescc.org/transportation` — LOADED-OK (200) — eligibility summary, fee prose, cancellation, subsidy
  - `https://www.routescc.org/intake` — LOADED-OK (200) — live intake form; its own barrier checklist names *"Physical disability"*, *"ODSP"*, *"Chronic Illness"*, *"Mental illness or anxiety"*, *"High expense due to illness/disability"*
  - `https://www.routescc.org/accessibility-vehicle` — LOADED-OK (200) — $10 van fee, 28-inch limit
  - `https://www.routescc.org/book` — LOADED-OK (200) — booking form + Jotform fallback
  - `https://www.routescc.org/handbooks` — LOADED-OK (200) — links the handbook PDFs
  - `https://www.routescc.org/services` — LOADED-OK (200) — all 11 programs with per-program contacts
  - `https://irp.cdn-website.com/b97d977a/files/uploaded/2026+Client+Handbook.pdf` — LOADED-OK (200, 541 KB, **19 pages**, extracted with `pypdf`) — **the source for every eligibility/fee/booking quote above**
  - `https://irp.cdn-website.com/b97d977a/dms3rep/multi/opt/NEWFEES2026-1920w.png` — LOADED-OK (200, 28 KB) — **the fee schedule, which exists ONLY as an image**
  - `https://www.questbus.ca` — linked, not loaded (out of axis)
- **Contact:** **(905) 722-4616** (x 1 for transportation) · fax 905-722-6098 · **info@routescc.org** ·
  **20849 Dalton Road, P.O. Box 160, Sutton West, ON L0E 1R0** — postal **L0E** ✅ York, not `M`.
  Office hours *"Monday to Thursday from 8:30 am to 4:00 pm, with staff available remotely on Fridays."*
  Social-programs contact: Emily Leibovitch, emily@routescc.org. (Source: handbook p.3 + site footer.)
- **Currency evidence:** the handbook is footered **"Last Updated April 2026"** on every page; it
  carries **five separate "*Updated 2026"** section flags and a **"*NEW 2026"** clause dated
  *"Effective May 1, 2026"* (SMS/email ride notifications). The fee image is named **NEWFEES2026**.
  A **Strategic Plan 2025–2030** is published. This is a live, actively-maintained 2026 program.
- **Confidence:** **HIGH.** All six tests pass: entity ✓ (York Region CIF grant rosters + CRA charity
  number) · URLs ✓ (9 loaded, all 200) · catchment ✓ quoted · in-population ✓ quoted from eligibility
  prose, disability limb un-age-gated · contact ✓ · currency ✓ (April 2026 handbook).
- **Modality + provenance:** handed to me by the critic as F1 with a fee/booking gap; I closed it by
  curl-probing the site's own link graph, then **reading the fee PNG as an image** and **extracting the
  19-page 2026 Client Handbook with pypdf**. Neither artefact is reachable by text fetch of the page.
- **New?** **YES — not in the inventory.** It sat in three of finder 08's grant tables and finder 03's
  CIF list, filed as "no disability hook — routing knowledge only."
- **⚠ Residual (phone):** the **dollar threshold / income test for the Fee Subsidy Assistance
  Program** is the one unpublished figure. Everything else is now sourced.

### A3-2 ⭐ ADAPT of Ontario (The Association for Differently Abled People Together) — accessible-van transportation + advocacy, Aurora
- **What it is:** an all-volunteer registered charity operating specially-equipped accessible vans
  24/7, plus advocacy and social activities, for people with disabilities in northern York Region.
- **Who runs it:** ADAPT of Ontario — **charity** (its own About page: *"We are incorporated as a NOT
  FOR PROFIT Charity with the Province of Ontario (622000), Registered Charity with Revenue Canada
  (#0900522/11), Registered with the Lotteries Commission of Ontario (# AFC 1898)"*).
- **Catchment (source's words):** healthline **Area Served: "Aurora and Newmarket and Surrounding
  areas"**; its own site claims municipal endorsement from *"the Region of York, the councils of
  Newmarket, Aurora, East Gwilliambury, Georgina, Toronto, Vaughan, York, Markham and Scarborough."*
- **Disability hook — QUOTED:** healthline **Eligibility / Target Population: *"People with physical
  or cognitive disabilities and their caregivers, seniors and veterans"***; Service Description:
  *"Accessible transportation for seniors, veterans using mobility aids and **people with physical or
  cognitive disabilities**… transportation to and from appointments, **school or work**"*. Its own
  mandate: *"to Improve the Quality of Life for the Differently Abled People of Ontario"*, objective 3
  *"To relieve conditions associated with disability."*
- **Ages:** **none stated, and "school" is an explicit named destination** — so children/students and
  working-age adults are contemplated. Disability is an independent qualifying limb alongside seniors
  and veterans; this is **not** a seniors-only body. IN SCOPE.
- **Cost / value (published, unusually precise for this layer):** *"Service - **$15 one way or $30
  return trip within Town of Newmarket** * **$2.75 per kilometre** for pick-up and dropoff locations
  outside Town of Newmarket * **caregivers accompanying clients travel free**"*. Own site: *"The
  caregiver always travels for free."* Agencies can be invoiced monthly: *"in most cases we invoice the
  agencies directly each month"* — a Passport/SSAH-relevant route.
- **Capacity / limits:** *"vans can accommodate up to 3 wheelchairs or other mobility vehicles such as
  scooters and 3 walk-ons"*; takes *"scooters, electric wheelchairs and Jerry chairs"*; **⚠ hard
  requirement: *"all wheelchair clients must be accompanied by caregiver"*.** Van hours on the
  registry are *"Tue-Fri 7am-5pm"*, while its own site claims *"24-hour, seven days a week"* —
  **CONFLICT, see residual.**
- **How to apply:** *"Email office or use contact form on website for information or to arrange
  transportation"*. No referral requirement published.
- **URLs:**
  - `https://www.centralhealthline.ca/displayService.aspx?id=220845` — LOADED-OK (200)
  - `https://www.adaptofontario.com/` — LOADED-OK (200, 279 KB) — About / Our Services / Contact / Donate
- **Contact:** **kimjalbert@adaptofontario.com** · **83 Mosaics Ave, Aurora, ON L4G 7L5** (postal
  **L4G** ✅ York, not `M`) · intersection Yonge St & Henderson Dr. ⚠ **No phone number is published on
  either the registry record or the org's own home page** — see residual.
- **Currency evidence:** the Ontario Health atHome registry record states *"This information was last
  completely updated on **July 7, 2026**"* — six weeks old, and the freshest currency signal in this
  axis. (The org's own site is undated and looks long-unrevised — the registry is doing the work here.)
- **Confidence:** **MEDIUM-HIGH.** Entity ✓ (registry + own site + charity registrations) · URLs ✓ ·
  catchment ✓ · in-population ✓ quoted · contact ⚠ **email + address only, no phone** · currency ✓
  (2026-07-07 registry update). Held below HIGH only on the missing phone and the hours conflict.
- **Modality + provenance:** `centralhealthline.ca` **taxonomy** walk — `listCategories.aspx?id=10012&region=YorkRegion`
  → category **10109 "Transportation - Accessible"** → the six in-York records. **Not found by any
  keyword search**; it is the first entry in the taxonomy listing.
- **New?** **YES — appears in NO finder file and in no inventory list.** This is a fresh entity, not a
  gap-fill on a known one.
- **⚠ Residuals (phone ledger):** (1) no published phone; (2) van hours **Tue–Fri 7am–5pm** (registry)
  vs **24/7** (own site) — the registry is far fresher, so treat 24/7 as stale marketing until confirmed;
  (3) the CRA charity number is in the pre-2000 format and its current CRA registration status is
  unverified (the CRA charity listing is a JS app I did not drive).

### A3-3 ⭐ CHATS — Community Transportation / iRIDEplus (⚠ the "seniors-only" assumption is WRONG)
- **What it is:** York Region's largest community-support transportation service — grouped
  volunteer/staff drives to medical appointments, Adult Day Programs, errands and social outings.
  **"CHATS provides over 3500 drives per month."**
- **Who runs it:** CHATS — Community and Home Assistance to Seniors; charity, Ontario Health-funded
  (*"Funded by: Ontario Health, CHATS fundraising"*).
- **Catchment (source's words):** *"residents of **York Region and South Simcoe**"*; registry Area
  Served: *"York Region and parts of South Simcoe, not including Innisfil and Essa"*. *"Non-medical
  drives will not be provided outside of York Region and South Simcoe."*
- **Disability hook — QUOTED, and this is the point of the whole axis:**
  > *"**Older adults and individuals aged 18 and over with physical or cognitive conditions who may be
  > challenged accessing public transportation.** Residents of York Region and South Simcoe."*
  (chats.on.ca/community-transportation/, "Transportation Requirements → Eligibility")
  > *"Service priority is given to **individuals who are not eligible for municipal transportation
  > services** and who require travel for life saving treatments or medical specialist appointments."*
  (Transportation Fact Sheet, Revised April 2026)
  The registry states it the same way: *"Older adults, and **persons over the age of 18 with a physical
  or cognitive condition** who find it physically/financially difficult to use taxis, **or are
  ineligible for municipal accessible transit**"*.
- **Ages:** **18+.** ⚠ Despite the organisation's name ("…Assistance to **Seniors**"), the transportation
  program's own published eligibility is **18 and over with a physical or cognitive condition** — an
  independent limb, not a senior sub-clause. **This is the title-vs-eligibility trap running in the
  helpful direction: the title excludes our population, the eligibility includes it.** Under-65 IN SCOPE.
  (Under-18 is OUT — the floor is real.)
- **Cost / value:** *"Local drive- **minimum $18.00 per round trip**. Long distance trips based on
  distance. Person served is responsible for any parking fees incurred. **Fees paid directly to the
  driver with exact change.** Price subject to change. **Subsidies may be available based on a fee
  assessment and availability of funds.**"* (Fact Sheet, April 2026).
  **The actual rate card — "Standard Rates, Return Trip", Effective May 1, 2026** (recovered by
  extracting the embedded PNG from the image-only PDF): **0–5 km $18.00 · 5–10 km $22.00 ·
  10–15 km $25.00 · 15–20 km $27.00 · 20–25 km $30.00 · 25 km+ minimum fee $34.00, then $0.52/km.**
  Registry adds *"then based on zone,
  and distance"*.
- **How to apply:** ***"Clients may self-refer"*** (Fact Sheet) — no referral needed; call
  **905-713-6596**; *"pre-booking required"*; *"consent to participate in a telephone assessment"*.
- **⚠ THE OPERATIONALLY CRITICAL LIMITATION — a family will hit this:**
  > *"**CHATS is unable to provide wheelchair-accessible transportation to residents of York Region.**
  > For accessible transportation needs, residents may wish to contact York Region Transit (YRT)."*
  (own site) — and the Fact Sheet's Limitations list repeats it: CHATS cannot support persons who
  *"reside in York Region and require wheelchair transportation."* The registry pins where accessible
  service DOES run: *"Wheelchair Accessible Transportation - For those living in **Bradford, West
  Gwillimbury and New Tecumseth** areas"* — i.e. the South Simcoe half of the catchment only.
  **So for a York wheelchair user, CHATS is not the answer — ADAPT (A3-2), Routes' one accessible van
  (A3-1) or YRT Mobility On-Request are.** This is exactly the kind of fact that turns a plausible
  referral into a wasted phone call.
- **Other published limits:** *"unable to support persons who require lifting and/or weight bearing
  assistance… demonstrate behaviour that may put others or themselves at risk"*; *"not require
  continuous supervision, unless travelling with an escort"*; *"CHATS drivers do not accompany clients
  into appointments"*; *"**Private drives are not available. Multiple clients will be transported at one
  time in the same vehicle**"*; grocery limit 2–3 bags; **Mon–Fri only**, pickups from 8:00 a.m.,
  final drop-off by 5:00 p.m. **Escorts travel at no extra cost** (registry: *"escorts are recommended,
  where appropriate, at no extra cost"*).
- **URLs:**
  - `https://chats.on.ca/community-transportation/` — LOADED-OK (200, 130 KB)
  - `https://chats.on.ca/wp-content/uploads/2026/05/Transportation-Fact-Sheet-May-2026-2.pdf` — LOADED-OK (200, 203 KB, 1 page, pypdf) — **"(Revised April 2026)"**, the single best source
  - `https://chats.on.ca/wp-content/uploads/2026/05/TR-Base-Rates-Effective-May-1-2026.pdf` — LOADED-OK (200, 19 KB). **pypdf extracts ZERO text — it is an image-only PDF; I extracted the embedded PNG with `pypdf`'s `page.images` and read it as an image. GAP CLOSED — see the rate table below.**
  - `https://chats.on.ca/transportation-services/` — **404** (the path in the registry record's Website field is stale; the live path is `/community-transportation/`)
  - `https://www.centralhealthline.ca/displayService.aspx?id=130408` — LOADED-OK (200), updated **April 6, 2026**
- **Contact:** **905-713-6596** · toll-free **1-877-452-4287** · fax 905-713-1705 ·
  **seniorshelp@chats.on.ca** · **240 Edward St, Suite 1, Aurora, ON L4G 3S9** (**L4G** ✅ York).
- **Currency evidence:** Fact Sheet *"(Revised April 2026)"*; base-rate sheet *"Effective May 1, 2026"*
  uploaded under `/uploads/2026/05/`; registry updated **2026-04-06**.
- **Confidence:** **HIGH** — all six tests pass, eligibility quoted from two independent sources (own
  site + own fact sheet) plus the funder's registry.
- **Modality + provenance:** critic's A3 target; reached via the centralhealthline taxonomy, then the
  org's own site (the registry's Website field 404s — I recovered the live path from the 404 page's nav).
- **New?** **YES as a program** — CHATS is referenced in the sweep (finder 01's Vaughan snow story;
  finder 07's Meals on Wheels) but **no CHATS transportation row is carried**, and the inventory has
  no CHATS entry at all.
- **⚠ Residual:** the zone-by-zone fare table (image-only PDF) — read it as an image or phone.

