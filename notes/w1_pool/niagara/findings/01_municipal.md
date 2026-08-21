# Niagara — modality `01_municipal` — FINDINGS

**STATUS: IN PROGRESS** (written early per the brief, re-saved as the sweep proceeds)
Agent model: **Opus (claude-opus-5)**, named explicitly.
Area: Regional Municipality of Niagara — **twelve** lower-tier municipalities, swept separately.
Date of every read below: **2026-08-21** unless stated.

**Declared sub-agents (both Opus, model named explicitly on the spawn, neither permitted to spawn any of its own):**
- **sub-west** — Grimsby · Lincoln · West Lincoln · Wainfleet · Pelham · Niagara-on-the-Lake → writes `findings/01_municipal_sub_west.md`
- **sub-east** — Fort Erie · Niagara Falls · Port Colborne · St. Catharines · Thorold · Welland → writes `findings/01_municipal_sub_east.md`
Their results are merged into this file when they land; until then those two files are the record.

---

# PART 1 — the regional-brand layer that is DELIVERED PER MUNICIPALITY
(This is my own leg. Everything here is read first-party from `nrtransit.ca` with `curl --compressed`,
body-verified, not status-verified.)

## ⭐ THE FIND OF THIS SWEEP — the in-town gap in the seven excluded municipalities is SETTLED, and it is worse than Phase A could see

Phase A's #1 open question was: *what fills the in-town gap for the seven municipalities whose
specialized-transit page says "You cannot travel within X"?* It flagged that a filename
(`grimsby-ondemand.png`) hinted at a local on-demand service **but that a filename is not a source.**

I found the source. The Microtransit page's zone map is an **iframe**, and the iframe's document
carries the complete zone table as structured JavaScript data — every zone, its hours, its permitted
destinations and its explicit "not available" notices.

- Parent: `https://www.nrtransit.ca/microtransit/` — **HTTP 200, 14,952 bytes, LOADED-OK**
  (`<title>Niagara Transit Plus | Microtransit | Shared Rides Across Niagara</title>`)
- Iframe child: `https://niagaratransit.tempurl.host/l/wp-content/uploads/umbraco-transit-schedules/microtransit-zones.html?v=2`
  — **HTTP 200, 50,215 bytes compressed / 204,531 bytes on disk, LOADED-OK**,
  `<title>Niagara Transit Plus - Microtransit Zones</title>`, a Leaflet map + a `zoneData` object.

⚠ **Read the host name before trusting it.** `niagaratransit.tempurl.host` *looks* like a staging
host, and the finder brief says staging hosts are archives and never sources. **This one is not an
archive: the live production page at `www.nrtransit.ca/microtransit/` embeds it as its map.** It is
first-party *by reference* — it is literally what a rider clicking the map sees today. I am recording
the provenance precisely rather than laundering it, and the confidence note reflects it.

I also read the map's own rendering function (`createPopupContent`) rather than guessing what the
data means, because the semantics are non-obvious:
> `const destinations = data.notice ? data.canTravelTo.filter(function(z){ return z !== zoneName; }) : data.canTravelTo;`
> …then `'Travel anywhere in:'` + the list, or if the list empties, `'Travel within: <zone> only'`.

So: **a zone's own name inside `canTravelTo` means in-town travel is available; a `notice` key means
it is not**, and the own-zone entry is stripped from the display.

### The two transit products, side by side, per municipality

`ST` = Niagara Transit Plus **specialized** transit (application-gated, disability).
`MT` = Niagara Transit Plus **microtransit** (open to anyone, no application).

| municipality | ST **within** own town | MT **within** own town | MT hours (first-party) |
|---|---|---|---|
| Fort Erie | ✅ YES | ✅ YES (`'Fort Erie Zone'`) | Mon–Sat 7am–11pm · **Sun/holidays NO SERVICE** |
| Grimsby | ❌ NO | ✅ **YES** | Mon–Sat 7am–11pm · **Sun/hol NO SERVICE** |
| Lincoln | ❌ NO | ✅ **YES** | Mon–Sat 7am–11pm · **Sun/hol NO SERVICE** |
| Niagara Falls | ✅ YES | ✅ YES (`'Niagara Falls Zone'`) | **Mon–Sat 6am–12am · Sun/hol 7am–9pm** (the only zone with Sunday service) |
| Niagara-on-the-Lake | ❌ NO | ✅ **YES, but IN-TOWN ONLY** (`canTravelTo: ['Niagara-on-the-Lake']`) | Mon–Sat 7am–11pm · **Sun/hol NO SERVICE** |
| Pelham | ❌ NO | ✅ **YES** | Mon–Sat 7am–11pm · **Sun/hol NO SERVICE** |
| Port Colborne | ❌ NO | ✅ **YES, but IN-TOWN ONLY** (`canTravelTo: ['Port Colborne']`) | Mon–Sat 7am–11pm · **Sun/hol NO SERVICE** |
| St. Catharines | ✅ YES | ✅ via six one-way sub-zones (below) | Mon–Sat 7am–11pm · **Sun/hol NO SERVICE** |
| Thorold | ✅ YES | ❌ **`active: false` — "No service at this time"** | none |
| **Wainfleet** | ❌ NO | ❌ **NO — `notice: "Travel within Wainfleet is not available."`** | Mon–Sat 7am–11pm · **Sun/hol NO SERVICE** |
| Welland | ✅ YES | ✅ YES (`'Welland Zone'`) | Mon–Sat 7am–11pm · **Sun/hol NO SERVICE** |
| **West Lincoln** | ❌ NO | ❌ **NO — `notice: "Travel within West Lincoln is not available."`** | Mon–Sat 7am–11pm · **Sun/hol NO SERVICE** |

### What this actually means — three findings a family needs and no page states

1. **FIVE of Phase A's seven are solved: Grimsby, Lincoln, Pelham, Niagara-on-the-Lake and Port
   Colborne CAN make an in-town trip — on MICROTRANSIT, not on specialized transit.** The specialized
   page's flat "You cannot travel within Grimsby" is true and is also the wrong end of the answer.
   The right answer is: *"Specialized transit won't take you across Grimsby, but microtransit will,
   it costs $3.50, the vans are wheelchair-accessible, and you don't need to be approved for it."*
   **Do not tell a Grimsby family there is no in-town option. There is one, under the other brand.**

2. ⚠⚠ **WAINFLEET AND WEST LINCOLN ARE EXCLUDED FROM IN-TOWN TRAVEL ON *BOTH* PRODUCTS.** Neither
   specialized transit nor microtransit will carry a resident from one address to another inside
   their own municipality — and neither has a fixed route. **These two municipalities have no public
   in-town transportation of any kind.** This is the sharpest single fact in the area and it is
   invisible from every page except the map's underlying data. It is the honest answer, and the
   honest follow-on is that an in-town trip in Wainfleet or West Lincoln is a private, family or
   charity problem, not a transit one.

3. **Outside Niagara Falls there is NO microtransit on Sundays or holidays anywhere in Niagara.**
   Every other zone reads `Sun/Holidays: No Service`. For the seven towns with no fixed route,
   Sunday is a day with no public transport at all. Niagara Falls alone runs Sun/hol 7am–9pm.
   Add: **Thorold's microtransit zone is `active: false`** — Thorold is covered by the St. Catharines
   fixed-route network and by in-town specialized transit, so it is not stranded, but a Thorold
   resident told to "use microtransit" has been told something untrue.

### The transit hubs, with the zones each one serves (first-party, from the same object)
A hub is where a microtransit leg hands off to a conventional bus. These are the real access points.

| hub | address | zones it serves |
|---|---|---|
| St. Catharines Bus Terminal | 70 Carlisle St, St. Catharines | Lincoln, Pelham, West Lincoln, Grimsby |
| Welland Bus Terminal | 160 East Main St, Welland | Pelham, West Lincoln, Wainfleet, Welland |
| Port Colborne City Hall | 66 Charlotte St, Port Colborne | West Lincoln, Wainfleet, Port Colborne, Fort Erie |
| Town & Country Plaza | 3643 Portage Rd, Niagara Falls | Niagara-on-the-Lake, Niagara Falls |
| Fort Erie Town Hall | 3 Municipal Centre Dr, Fort Erie | Port Colborne, Fort Erie |
| Outlet Collection at Niagara | 300 Taylor Rd, Niagara-on-the-Lake | Niagara-on-the-Lake |
| Niagara College Glendale Campus | 135 Taylor Rd, Niagara-on-the-Lake | Niagara-on-the-Lake |
| Canadian Drive Hub | Canadian Drive, Niagara Falls | Niagara Falls |
| Main and Ferry Hub | Main St, Niagara Falls | Niagara Falls |
| Morrison-Dorchester Hub | Morrison St & Dorchester Rd, Niagara Falls | Niagara Falls |
| Fort Erie Smart Centre | 1135 Thompson Rd, Fort Erie | Fort Erie |
| Fort Erie Centennial Library | 136 Gilmore Rd, Fort Erie | Fort Erie |

⚠ **Cross-check against Phase A:** Phase A recorded a **3 May 2026 notice that the Morrison Dorchester
Hub counter closed**. The live zone data still lists **Morrison-Dorchester Hub** as an active
Niagara Falls hub. These are not necessarily in conflict — a staffed *counter* closing is not the
same as a *hub stop* closing — but **do not publish the Morrison-Dorchester Hub as a place to speak
to a person.** Flagged, not resolved.

### St. Catharines microtransit is six ONE-WAY sub-zones, not one zone
`Riverview South → Riverview North` · `Port Weller → STC North` · `Lakeshore → STC North` ·
`STC West 1 → STC West 2`. Each destination zone carries `receivesFrom` and an empty `canTravelTo`,
which the map renders as **"Receives trips from: …"** — i.e. those legs run in one direction only.
St. Catharines has a full fixed-route network and in-town specialized transit, so nobody is stranded,
but "take microtransit home again" is not reliably true there.

### Currency evidence on the zone data
`Fort Erie: startDate: 'Service starts Monday, April 27'` and
`Niagara Falls: startDate: 'Service starts Sunday, April 26'` — these match Phase A's independently
sourced dated notices (NT+ Niagara Falls expansion **26 Apr 2026**; Route 751 Fort Erie **27 Apr
2026**). Two unrelated modalities agreeing dates the data current to **spring 2026**.
**Confidence: high** on the content; **medium-high** on it being the current published state, because
the host name is a temp/staging host even though production embeds it.

---

## Niagara Transit Plus (NT+) — SPECIALIZED TRANSIT — the full operational layer
- **What it is:** the region's application-gated, door-to-door, shared-ride disability transit,
  branded regionally and listed per municipality.
- **Who runs it:** Niagara Transit Commission (a municipal service board of Niagara Region under
  **s. 196 of the Municipal Act, 2001**, established by **Regional By-law 2022-38**) — regional tier.
- **Which municipalities:** all twelve, with the in-town differences tabled above.
- **URLs:** `https://www.nrtransit.ca/specialized-transit/` — **200, 28,260 bytes, LOADED-OK**
  (`/specialized/` 404s — the nav label and the path differ) ·
  `https://www.nrtransit.ca/about-niagara-transit/policies-and-by-laws/` — **200, 46,603 bytes,
  LOADED-OK** — this is where the **full eligibility policy text lives, inline in an accordion**.

### ⭐ The Specialized Transit Eligibility Policy — recovered from a collapsed accordion
The specialized page only says *"To review our new Specialized Transit Eligibility Policy, go to
Policies and By-Laws."* That page renders as collapsed accordions; **the complete policy text is in
the raw HTML** and came out with a plain `curl --compressed`. This is the accordion trap the brief
warns about, hit in the useful direction.

**Who is eligible, verbatim:**
> "Individuals may be eligible for specialized transit services if they: Are a resident of a
> long-term care home; **or** Are a person with a disability whose disability prevents them from
> using conventional transit services some or all the time."

**What eligibility is explicitly NOT based on, verbatim** — this is the paragraph that answers the
question families actually ask, and no landing page carries it:
> "It is important to note that eligibility is not based on: **Income level** · **An absence of
> conventional transit in a person's area** · Distance of local transit stops from the individual's
> home, **unless their disability prevents them from travelling more than [200] meters** · The
> eligibility of other customers whose disability may appear similar to yours"

(The `[200]` square brackets are in the published text — an unresolved drafting placeholder on a
live policy. Recording it as published; do not tidy it.)

> "A doctor's diagnosis doesn't determine eligibility. Instead, we assess the practical challenges
> you encounter with public transit."
> "Eligibility is not guaranteed based on the presence of a particular disability or type of diagnosis."

**Three categories** (per IASR under the AODA): **Unconditional** (any time, any situation) ·
**Conditional** (specific situations only) · **Temporary** (a limited period).

**Named conditional grounds — genuinely useful and never surfaced:**
- Seasonal: **"Winter only due to snow, ice, or cold (November 1 – April 30th)"**; **"Summer only
  due to heat (May 1 – September 30)."**
- **"Travel to specific medical treatments"** — "complex medical needs and/or frequent medical
  appointments that result in medical fatigue (e.g., dialysis or chemotherapy)".
- **"Travel to day programs"** — "If an applicant participates in days programs for people with
  disabilities, they may be eligible for service to and from day programs." **A direct hook to the
  developmental-services day-program population.**

**Functional limitations that may qualify** (published examples): physical · sensory (hearing/vision
loss causing wayfinding difficulty) · **mental health** ("difficulty in regulating behaviour,
communicating, and keeping yourself safe on conventional transit") · **cognitive** ("difficulty
understanding routes, recognizing a stop, or being able to ask for help") · medical (e.g. liver
failure, cancer — pain, fatigue, weakness) · other (seizure disorders, pain disorders, chronic
fatigue syndrome).

**Decision timeline:** *"NT+ applicants will receive their eligibility determination within 14
(fourteen) days following submission of their complete application form."*

**Recertification — a deadline nobody is told about:** unconditional and conditional eligibility runs
**3 years**; a renewal form is sent **90 days before expiry** (digitally if an email is on file,
otherwise on paper); *"Eligibility for customers who do not recertify will expire 3 (three) years
from the date of their initial eligibility decision."* Separately, **an account deactivates after 24
months of non-use and requires a NEW application with updated medical information.**

**Who may complete Part 2 — the professional list is much wider than "your doctor":**
Licensed Physicians · Physiotherapist · Registered Nurse · Licensed Chiropractor · Occupational
Therapist · Certified Psychologist/Psychiatrist · Licensed Optometrist/Ophthalmologist ·
**Ontario Disability Support Program Social Worker** · Dialysis Registered Social Workers.
**An ODSP social worker can sign the form.** That removes a real barrier for a family without a
family doctor, and it appears nowhere but this policy.

**Support-person designations (three distinct things, easily conflated):**
- **Occasional Support Person** — a profile designation; one support person travels **at no
  additional cost**; a support person card is issued and shown at boarding.
- **Mandatory Support Person** — *"If a mandatory support person is not present with an NT+ customer
  at the time of pickup, **service will be denied**."* Applied only where there is no other
  reasonable way to protect health or safety.
- **Hand-Off designation** — *"requires customers to arrange for and to have a person waiting for
  them at the drop-off location."* **A caregiver must be at the other end or the trip fails.**
- **Companions** are NOT support persons: one companion allowed if space permits, **and companions
  pay full fare**. Dependent children 12 and under ride free.

**Visitors:** a visitor with specialized eligibility elsewhere can use NT+ in Niagara — their **home
service provider must send a referral**; NT+ then grants eligibility matching the home determination,
**temporary, up to 6 months**, after which another referral is needed.

**Appeals — and a discrepancy with Phase A worth stating on both sides:**
- Live policy (read 2026-08-21): panel of three — a Third-Party Medical Professional, a **Joint
  Accessibility Advisory Committee** member *or* an NT+ customer, and a Niagara Transit Plus
  representative. **"The Appeals Panel shall meet once per month. Appeals decisions will be made
  within 30 (thirty) days of receipt of the appeals request. The appeals decision will stand for
  three (3) years without further appeal…" "The decision of the appeals panel is final."**
- Phase A, from the appeal-form PDF (`Published Time: Tue, 28 Apr 2026`): **an appeal must be filed
  within 60 CALENDAR DAYS of the date on the eligibility decision letter.**
- **Both are true and they answer different questions** — 60 days is the rider's filing deadline
  (PDF only), 30 days is the panel's answering deadline (policy only). **Neither page carries both.**
  Publish both, sourced separately. The live policy does NOT state the 60-day filing window, so a
  rider reading only the website would never learn their deadline.
- Appeal is free. Routes: online form `https://niagaratransit.ca/ntplus-appeal-form/`, or the PDF by
  email, or post to **ATTN: Niagara Transit Plus Appeals, 8208 Heartland Forest Rd, Niagara Falls,
  ON L2H 0L7**.

**How to apply (live page, 2026-08-21):** two-part form — Part 1 by the applicant, Part 2 by a
registered professional. Online, downloadable, **in person at the St. Catharines Terminal (70 Carlisle
St) and the Welland Transit Terminal (160 East Main St)**, or **posted to you if you phone
1-833-678-5463 Option 1** (Mon–Sat 7am–7pm). A medical/health professional may complete Part 1 on the
applicant's behalf and submit, after which Part 2 unlocks.
⚠ **Email-address correction, both sides quoted.** Phase A carried
**`applications@niagaratransit.ca`** (from the appeal-form PDF). The **live** specialized-transit page
says **"Email the completed Part 2 to `applications@nrtransit.ca`"** — three times. Phase A also noted
Thorold's page gives `applications@nrtransit.ca`. **Publish `applications@nrtransit.ca`**; the
`niagaratransit.ca` variant appears only in the PDF. Both domains resolve (`niagaratransit.ca` 301s
to `nrtransit.ca`; `www.niagaratransit.ca` does not resolve).
**To update your file:** `applications@nrtransit.ca`, or **1-833-678-5463 ext. 201, Mon–Fri
8:30 a.m.–4:30 p.m.** (a different number-and-hours pair from the main customer-service line).

**Operating rules that change a caregiver's plan** (all first-party, specialized page):
up to **60 minutes** on board · **15-minute pick-up window** · driver waits **5 minutes** then marks a
no-show · **one-hour gap required between bookings** and *"you must exit the vehicle at the end of each
trip"* — you cannot stay aboard between two appointments · **no destination or time changes in
transit** · trips bookable **up to 7 days ahead**.
**Booking-limitation formula, verbatim:** *"Within 30 days, if a client has at least 4 late cancels or
no-shows, and the total of their late cancels and no-shows is 40% of their total bookings in those 30
days, they get added to the Booking Limitation list. The booking limitations last for 1 week; they can
only have 4 rides booked at any given time, and they can only book 48 hours in advance while limited."*
**Three limitations can lead to suspension from the service.** A late cancel is anything inside 4 hours.
**Door-to-door means a specific number of steps:** ramp only (no steps) for wheelchairs/scooters;
**2 steps** for a cane/walker user; **2 steps** for an ambulatory customer. Drivers **will not drive
under a canopy** and will park outside it.
**Scooter size limit:** larger than **0.76 m (30 in) wide or 1.27 m (50 in) long, or combined weight
over 363 kg (800 lb)** may be refused. (The Microtransit Rider Guide states the same limit as
**32 in wide** — a 30-vs-32-inch discrepancy between two live NT pages. Flagged, not resolved.)
**Winter access condition — the one that collides with the snow-clearing gap:** *"We kindly ask that
you clear away any snow and ice leading to the first accessible door of your residence… If the streets
near your home are not safe for travel due to snow and ice, our team will reach out to inform you
about any necessary trip cancellations."* and *"Unsafe driveways or sidewalks may result in trip
cancellation."* **In eight of twelve municipalities there is no snow-clearing help — so the resident
whose disability qualifies them for specialized transit is the same resident required to clear their
own path or lose the trip.** NT does add: *"If you're unable to clear the path, please contact us so
alternate arrangements can be considered."* That sentence is worth carrying verbatim; it is the only
published relief.

### ⚠ A live-page contradiction inside NT's own policies — do not ingest the older clause
The **specialized-transit page** states: *"As of Tuesday, Feb. 10, 2026, Niagara Transit Plus will
permit the use of Child Restraint Systems on its Voyago service"*, with a booking option
*"Child 12 and Under Requiring a Car Seat"*, and *"Effective Feb. 17, 2026, taxi service will no
longer be provided for trips involving children who require a child restraint system."*
The **Policies and By-Laws page**, in the *Children Twelve Years of Age and Under Travelling on
Specialized Transit* policy, still says the opposite: *"NT and its contractor's vehicles do not have
suitable restraint systems for car seats and/or booster seats; therefore, **they are not permitted for
use while on board**. Children or infants must be removed from car seats and held in the lap of their
parent/guardian or support person."*
**The dated Feb 2026 notice is the current rule; the policy page carries a superseded clause with no
date on it.** A parent of a disabled toddler reading the policy page would be told the wrong thing.
Carry the Feb 10 2026 position, and record the policy page as stale on this point.

### ⚠ What the specialized page PROMISES and does not deliver — record this as a gap, not as data
Its framing sentence is:
> "Niagara Transit offers various specialized transit services across different areas of Niagara.
> **A unique provider serves each area with varying operating hours and features.**"
I read all twelve municipality blocks in the raw HTML. **Each one contains only a "Direct Service
Zones" list and, for seven of them, the exclusion sentence. No provider is named for any municipality.
No hours are given for any municipality. No per-municipality booking number is published.** The page
asserts per-area variation and then publishes none of it. Phase A's open question #2 ("the identity
of the unique provider per municipality") is **still unresolved and is unresolvable from this page** —
the only per-area operational data NT publishes anywhere is the microtransit zone table above.
**Do not infer twelve providers from that sentence, and do not write "Niagara Transit" as the operator
of a named municipal service.** The one contractor named anywhere first-party is **Voyago**, named in
the Feb 2026 child-restraint notice — and the brief's standing rule is that we never name the
contractor to a family.

### The seven exclusion sentences, quoted from the live page (2026-08-21) — confirming Phase A
> "You cannot travel within Grimsby." · "You cannot travel within Lincoln." · "You cannot travel
> within Niagara-on-the-Lake." · "You cannot travel within Pelham." · "You cannot travel within Port
> Colborne." · "You cannot travel within Wainfleet." · "You cannot travel within West Lincoln."
Fort Erie, Niagara Falls, St. Catharines, Thorold and Welland each list their own municipality inside
their own Direct Service Zones and carry no exclusion sentence. **Independently re-read and identical
to Phase A. High confidence.**

- **Already carried?** No — `grep -i` against `data/local_resources.csv` and `data/programs.csv`
  pending in the hunt record.

---

## Universal Support Person Pass — the disability benefit Phase A found and we do not carry
- **What it is:** a free, medically-confirmed pass that lets a support person travel free with a
  disabled rider on **both** conventional and specialized transit anywhere in Niagara.
- **Who runs it:** Niagara Transit (regional).
- **Which municipalities:** all twelve — "across the Niagara region".
- **Disability hook — verbatim, from `https://www.nrtransit.ca/rider-information/accessibility/`
  (HTTP 200, 11,532 bytes, LOADED-OK):**
  > "**Universal support person pass** — This pass is provided to those riders who require an
  > attendant while riding on conventional or specialized transportation, across the Niagara region.
  > Applicants must apply for the pass and have a medical professional confirm the requirement for a
  > support person. **The support person rides for free and there is no charge for the pass.**"
- **Cost / value:** free pass; support person travels free. Against a **$100 adult 31-day pass** or
  **$3.50 a ride**, a daily-attendant household saves the full second fare — on the order of $1,200 a
  year for a rider travelling daily.
- **How to apply — the actual route, which the accessibility page does not spell out in prose:** the
  page's button links to **`https://forms.nrtransit.ca/Support-Person-Application`** (title attribute
  "Personal Support Person"). The Fares page carries the same link labelled simply "Support Person
  Application". A medical professional must confirm the need.
- **Ages:** not stated — no age limit published, so it is in scope for a child and for an adult.
- **Confidence: high** on existence, wording and the application URL; **medium** on the process detail
  (the form itself is behind a forms host and was not submitted).
- **Modality + provenance:** found on the accessibility page, link recovered from the raw HTML
  (`href="https://forms.nrtransit.ca/Support-Person-Application"`), corroborated on the Fares page.

### ⚠ There are THREE different free-support-person routes in Niagara and they are not the same thing
Do not collapse them:
1. **Universal Support Person Pass** (above) — apply, medical confirmation, a pass is issued, works on
   conventional **and** specialized.
2. **The NT+ specialized profile designation** — assigned through the *specialized eligibility*
   application, not by applying for a pass; issues a **support person card**; "1 (one) support person
   will be able to accompany an NT+ specialized customer **at no additional cost**." It has a
   **Mandatory** variant under which **service is denied if the support person is absent**.
3. **A blanket fare exemption on the Fares page**, requiring no application at all —
   > "What riders are exempt from fares? … **Persons and support persons carrying a CNIB
   > identification card** … **One support person along with a valid fare-paying customer who requires
   > assistance while travelling on public transit** …"
   **A CNIB card holder and their support person ride free with no municipal application whatsoever**,
   and a support person accompanying any fare-paying customer who needs assistance is already exempt.
   That third route is the fastest answer for a family and it is buried in a fares FAQ.
   (Also fare-exempt: children 12 and under, active-duty military, veterans with a Canadian Armed
   Forces Veteran's Service Card, first responders on duty, NTC employees.)
- **Already carried?** No — pending grep, recorded in the hunt file.

---

## Fares — uniform across all twelve, and it refutes a stale municipal page
`https://www.nrtransit.ca/fares/` — **HTTP 200, 11,329 bytes, LOADED-OK**.
(⚠ `/fares/fares-and-passes/` returns **HTTP 404 carrying 34,474 bytes of full site chrome** — the
measured Niagara false-signal, this time a true 404 that looks like a page. The real path is `/fares/`.)

**"Niagara Transit Fare Prices — As of July 1, 2025"** (a dated first-party fare table):

| category | cash / single | 10-ride | 31-day |
|---|---|---|---|
| Adult 18–64 | $3.50 | $31.00 | **$100.00** |
| Senior 65+ | $3.50 | $20.00 | $55.00 |
| Youth 13–17 | $3.50 | $25.00 | $75.00 |
| 12 and under | **Free** | — | — |

Two hours of unlimited transfers on one fare, in any direction. **The same $3.50 applies on
conventional buses, microtransit AND specialized transit** — specialized transit is not fare-penalised.
Transfers work across all three. Exact cash only on board; no credit/debit; US currency at par.

⚠ **CORRECTION, both sides quoted, to a stale municipal page Phase A flagged.** Phase A reported that
**Lincoln's own transit page still publishes 2022-era fares of "$3 within Lincoln / $6 elsewhere."**
The regional operator's dated table says **$3.50 flat, region-wide, as of 1 July 2025**, with no
inside/outside distinction anywhere. **A Lincoln resident reading their own town's website is being
quoted a fare structure that no longer exists**, and the direction of the error matters — they would
expect to pay $6 for a trip that costs $3.50. (Lincoln's page itself is sub-west's leg; this is the
regional half of the correction.)

---

## Niagara Transit Benefit Pass — confirmed as an ONTARIO WORKS product, not a generic low-income one
`https://www.nrtransit.ca/fares/transit-benefit-pass/` — **HTTP 200, 10,334 bytes, LOADED-OK**.
- **What it is:** a **$50** monthly bus pass — against a $100 adult 31-day pass, a **50% discount**.
- **Who runs it:** *"a partnership between Niagara Region and Niagara Transit"* — **administered by
  regional Ontario Works**, delivered by Niagara Transit. Regional; **no municipality runs its own**.
- **The door a family walks through depends on which of two they are, and the brief's distinction is
  the real one:**
  - **OW or ODSP recipients — automatic.** *"OW and ODSP recipients automatically qualify for the
    Niagara Transit Benefit Pass starting July 1, 2025."* Proof = **the monthly payment statement**
    (mailed, or in **MyBenefits**); an OW client may instead request a proof-of-eligibility letter
    **from their Casemanager**. **No income test, no application form.**
  - **Everyone else — a full financial-eligibility application** to regional OW: complete an
    application, **one piece of ID for every member of the household** (birth certificate, driver's
    licence, health card or citizenship document) and **proof of income for the household** (bank
    statements, pay stubs, pension stubs). *"After submitting your application, a staff member will
    contact you to review it."*
  - So **an ODSP household is one document away and a working-poor household is a means test away.**
    That is the difference between "an OW product" and "a low-income product", and the page makes it.
- **Not eligible:** *"Full-time post-secondary students are not eligible for the Transit Benefit Pass."*
- **⚠ Approval must precede purchase:** *"Applications for financial assistance must be approved by
  Niagara Region before purchasing a transit pass. **Requests for reimbursement for transit passes
  which have already been purchased are not an eligible item.**"*
- **Apply:** online at **owbenefits.niagararegion.ca** · phone **905-641-9960 ext. 6072** · fax
  905-984-6759 · post to the **Ontario Works Discretionary Benefit Team, 234 Bunting Rd., St.
  Catharines, L2R 6Z4**.
  ⚠ **905-641-9960 is the St. Catharines Community Service Office number** and **234 Bunting Rd is the
  St. Catharines Community Service Office address** (see the CMSM counters below). The fare subsidy is
  an OW discretionary benefit wearing a transit badge.
  Note the postal codes differ between the two uses of 234 Bunting Rd — the CSO list gives **L2R 7C2's
  neighbour** while the benefit page posts to **L2R 6Z4**. Use L2R 6Z4 for posting a benefit application.
- **⚠ THE ACCESS COST NOBODY STATES — and it is a west-Niagara problem again.** Approval is not the
  end. You must then be **verified IN PERSON**:
  - **Option A (Transit app):** get verified in person at **the St. Catharines Bus Terminal or the
    Welland Bus Terminal** — *only those two* — presenting valid ID plus either your OW/ODSP benefit
    statement or your approval form, and a unique email address. You then get a one-year entitlement
    to buy the $50 pass in the app each month.
  - **Option B (physical pass):** get verified in person at a **Transit Benefit Pass Outlet** and buy
    on site. *"Only the verified individual can purchase the pass in person. Customers must bring
    accepted verification documents and a valid ID **for each purchase**."*
  - **Two terminals serve twelve municipalities, both at the eastern/central end.** A Grimsby, Lincoln
    or West Lincoln resident — the three with no OW counter either — must travel to St. Catharines or
    Welland to collect a subsidy they qualify for on paper, **and under Option B must do it every
    month.** The outlet list is an on-page anchor (`#transit-benefit-pass-outlets`) rendered from a map
    widget; **I could not extract the outlet addresses from the served HTML** — recorded as an open
    item rather than guessed.
- **Contact:** info@niagaratransit.ca · 1-833-678-5463.
- **Confidence: high** — every element quoted from the live page; the July 1 2025 auto-qualify date is
  stated on-page and independently matched Phase A.

---

## The two Niagara Transit phone numbers — Phase A's open item #3, still open, now narrowed
Every visible customer-service number across every page I read is **1-833-678-5463**
(Mon–Sat 7 a.m.–7 p.m., Sun/holidays 10 a.m.–6 p.m., after-hours answering service and emergency
connection). Phase A found the site's embedded schema.org Organization block carrying
`"telephone":"1-833-825-3678"`. **Publish 1-833-678-5463.** Useful extensions found this pass:
**Option 1** = specialized/NT+ booking and applications (also the line to call for an urgent trip
*during* an eligibility review); **ext. 1** = microtransit booking for riders without a smartphone;
**ext. 201** = updating your specialized-transit file, Mon–Fri 8:30–4:30.

---

# PART 2 — property-tax relief: the regional instrument AND the twelve municipal counters

## The regional programme — read first-party, and the instrument is NOT published
`https://www.niagararegion.ca/government/budget-taxes/default.aspx` — **HTTP 200, 23,074 bytes,
`<title>Property Taxes - Niagara Region, Ontario</title>`**.
**False-200 control run:** `https://www.niagararegion.ca/zzz-not-a-real-path-control.aspx` returned
**HTTP 200 with a 9,913-byte body titled "Page not Found - 404 Error"** — byte-for-byte the size Phase A
measured. I `cmp`-ed every niagararegion.ca page in this pass against that control; all were DIFFERENT,
so every read below is a real body. **This detector works and should be used in every Niagara sweep.**

### **"Low-income seniors and low-income disabled persons"** — verbatim eligibility
> "If you are a senior over 65 years of age **or a low-income person with a disability** and own your
> principal residence in Niagara, you may be eligible for an annual deferral of either all or part of
> your property tax increases."
> Applicant: "65 years of age or older and in receipt of the monthly Guaranteed Income Supplement
> provided under Part II of the Old Age Security Act (Canada) **- or - Disabled and in receipt of
> on-going benefits under the Ontario Disability Support Program.**"

**It is a DEFERRAL, not a cancellation and not a rebate**, and it defers **tax INCREASES**, not the
bill. Do not overstate it.

### The mechanics — from the application form, which is where the real terms live
`https://www.niagararegion.ca/government/budget-taxes/pdf/property-tax-deferral-senior-and-low-income-form.pdf`
— **HTTP 200, 157,351 bytes, LOADED-OK**, 4 pages, extracted locally with `pypdf`.
**Currency evidence, three independent stamps on the same artifact:** the page footer reads
**"| July 2024"**; the PDF metadata `/CreationDate` is `D:20240625160454-04'00'`; and the HTTP
`Last-Modified` header is **`Tue, 25 Jun 2024 22:09:45 GMT`**. This is the current published form.

Terms, verbatim from page 3 ("Details of tax deferral"):
- **"The accumulated amount of deferral cannot exceed 50 per cent of the current assessed value of the
  property"**
- **"In the event a tax deferral is granted, no interest charges will be added to the amount deferred"**
  — **interest-free**, which is the single most valuable term and appears nowhere on the web page.
- **Repayment "will be due and payable to the Area Municipality on: Transference of title of the
  property · Disposition of property · Applicant ceases to be eligible for deferral of taxes"** — so it
  is a lien-like obligation that comes due on sale or on losing eligibility. A family must understand
  this is borrowed, not forgiven.
- **"Application must be addressed to the Municipal Treasurer and submitted to the local area
  municipality in which the property is located"**
- **"Deadline for submitting an application is Feb. 28 of the following year that the tax relief is
  being requested"** — and **"application for deferral must be made on an annual basis"**. **It does
  not roll over.**
- Current taxes only, not arrears; taxes must be current.

**Proof required, per the form:**
- Low-income seniors: **GIS** — "Form T4A-OAS or Notice of Qualification", plus age proof.
- **Low-income disabled persons: ODSP — "T5007 slip or Notice of Qualification".**
- **"Note: If an application for benefits is pending approval or under appeal, a photocopy of the
  completed application must be attached to this application."** — **an ODSP applicant still waiting
  for a decision, or appealing one, can apply now rather than losing the year.** That is a real
  affordance and it is buried on page 2 of a PDF.
- The office-use box confirms the arithmetic: `Prior years annual property taxes` − `Less dollar
  threshold` = `Amount to be deferred`, capped against `50 per cent of Current Value Assessment`.
  **The form does not print the dollar threshold.** Phase A recorded it as "$200" from a municipal
  page; I could not corroborate that figure from the Region and am not carrying it.

### ⚠ The instrument the task asked for: **Niagara Region does not publish one**
Neither the tax page nor the 4-page application form names a **by-law number** or a **Municipal Act
section**. I read both in full. Phase A recorded "By-law 87-2001" (and noted Fort Erie's page citing
96-2006) — **those came from municipal pages, not from the Region**, and I could not confirm either
first-party from `niagararegion.ca`.
On the statutory side: this is the mandatory relief programme every upper-tier and single-tier
municipality must have under **s. 319 of the Municipal Act, 2001**, with the deferred amount securing
against the property under **s. 319(4) and s. 349(3)** — consistent with the form's "due and payable on
transference of title" clause. **Confidence MEDIUM**, and flagged as such: I established the section
from secondary Ontario municipal sources (a Peel Region staff report and a Windsor application form),
**not from e-Laws** — `ontario.ca/laws/statute/01m25` served a **JavaScript shell yielding only 425
characters of text**, so I could not quote the statute itself. **Do not publish a section number to a
family as if the Region had cited it.** The by-law number is an open item for Phase B.

### ⭐ CORRECTION to Phase A — **Thorold is NOT on the Region's application form**
The form's page 4, "Area Municipal Addresses", lists **ELEVEN** municipalities. Verbatim, in the
form's order: City of Niagara Falls · City of Port Colborne · City of St. Catharines · City of Welland ·
Town of Fort Erie · Town of Grimsby · Town of Lincoln · Town of Niagara-on-the-Lake · Town of Pelham ·
Township of Wainfleet · Township of West Lincoln.
**The City of Thorold is absent.**

- **What Phase A carried:** *"NOTL, Pelham, Thorold and Welland do NOT advertise the regional deferral
  on their own tax pages at all, **though all four are named on the Region's application form.**"*
- **What the source says:** three of those four are named; **Thorold is not.**

Both sides quoted, per the correction rule. The consequence is concrete and worse than Phase A's
version: **a Thorold resident on ODSP gets no mention of this programme on their own city's tax page
AND no address for it on the Region's form.** Thorold is the regional seat — the Region's own head
office is at 1815 Sir Isaac Brock Way, Thorold — which makes the omission easy to miss and easy to
mistake for "Thorold is covered by the Administration office." It is not: the Administration office is
not a municipal Treasurer. **Thorold's tax office must be sourced directly.** (Thorold is sub-east's
municipality; flagged to it here so the two legs converge on it.)
⚠ Also on that page: **the form gives Grimsby as "160 Livingston Avenue, Grimsby, ON L3M 4G3"**, while
Phase A read **L3M 0J5** off grimsby.ca for the same building. Same street address, two different
postal codes; the Region's form is from July 2024 and Grimsby's building is new. **Both sides quoted;
prefer the Town's own code (L3M 0J5) and treat the form's as stale.**

### The other two regional tax measures, both disability-relevant
- **"Homes built for people with disabilities"** — a **provincial** property-tax **exemption**, and I
  can now put a number on what Phase A found: *"**Ten per cent of the assessed value** of new homes
  built to accommodate seniors or persons with disabilities will also be exempt from property
  taxation."* Previously only alterations/additions to an existing home were exempt; this extends it
  to a new build with custom-built features, for people "who would otherwise require care in an
  institution (premises where on-site care is provided)." Contact **1-866-296-6722** (MPAC /
  Assessment Office). **Genuinely obscure, materially valuable to a family building accessibly.**
- **Charitable rebate** — Council must rebate **a minimum of 40 per cent** of taxes payable by a
  registered charity, with discretion 0–100% for charity-like organisations; applied at the **local**
  municipal tax office; form at `.../pdf/tax-rebates-for-charitable-organizations-application-form.pdf`.
  Relevant to a disability non-profit, not to a family. Out of scope for a row; noted.
- Out of V1's 0–65 band but recorded: **Senior Homeowners' Property Tax Grant**, provincial, up to
  **$500**; and a **heritage-property** rebate under **Municipal Act s. 365.2** which only **Fort Erie
  and Port Colborne** have adopted (Fort Erie 905-871-1600, Port Colborne 905-835-2900) — the Region
  matches locally-adopted reductions. Not disability. No row.

### One genuinely stale paragraph on the Region's live tax page
> "Due to the pandemic, property assessments for the 2023 and 2024 property tax years will be based
> what your property was worth on Jan. 1, 2016."
Future tense, about tax years that are two and three years past, in August 2026 (the sic is theirs).
**Do not ingest an assessment-cycle statement from this page.**

---

# PART 3 — the CMSM counters, and the regional benefits actually delivered at them

## The five Community Service Offices — CONFIRMED, byte-level, and the phones really do pair
`https://www.niagararegion.ca/social-services/work-locations.aspx?q=Community+Service+Office`
— **HTTP 200, 13,908 bytes, real body** (`cmp` against the 404 control: DIFFERENT),
`<title>Offices, Centres and Facilities - Niagara Region, Ontario</title>`. Read 2026-08-21.
Independently re-read and **identical to Phase A**.

| office | address | phone | hours |
|---|---|---|---|
| **Administration** | 1815 Sir Isaac Brock Way, Thorold | 905-984-6900 | 8:30 a.m. – 4:30 p.m. |
| **Fort Erie** | 1264 Garrison Rd., Unit 12 | **905-354-3561** | 8:30 – 4:30 |
| **Niagara Falls** | 5853 Peer St. | **905-354-3561** | 8:30 – 4:30 |
| **Port Colborne** | 92 Charlotte St. | **905-734-7975** | 8:30 – 4:30 |
| **St. Catharines** | 234 Bunting Rd. | **905-641-9960** | 8:30 – 4:30 |
| **Welland** | 250 Thorold Rd. West | **905-734-7975** | 8:30 – 4:30 |

**Three phone numbers, five counters, twelve municipalities.** Fort Erie + Niagara Falls share
905-354-3561; Port Colborne + Welland share 905-734-7975; St. Catharines is alone on 905-641-9960.
**Seven municipalities have no counter at all** — Grimsby, Lincoln, West Lincoln, Wainfleet, Pelham,
Niagara-on-the-Lake and Thorold. The Thorold address is the **Administration** office, which is the
Region's head office, not a walk-in service counter. **The entire west end (Grimsby, Lincoln, West
Lincoln) has no OW counter**, is in a different local calling area, has no fixed-route bus, and — per
Part 1 — must travel to St. Catharines or Welland in person to collect the transit subsidy that would
pay for the trip. That stack of four facts is the single clearest statement of west-Niagara access
cost in this area.

### What the counter actually does — the regional benefit set behind the door
`https://www.niagararegion.ca/social-services/discretionary-benefits/default.aspx` — **200, 13,192 B,
real**. Framing, verbatim: *"If you're an Ontario Works **or Ontario Disability** client, **or a
low-income resident**, you may be eligible for additional benefits."* Five streams: Dental and
Dentures · Funeral and Burial Services · **Health** · Housing Stability · **Utility Relief**, plus the
Niagara Transit Benefit Bus Pass.

## ⭐ NEW ROW — Niagara Region Discretionary Health Benefits (the CMSM's disability-equipment top-up)
Phase A did not have this, and it is the most directly disability-relevant thing at the regional tier.
- **What it is:** regional funding that pays for disability and health equipment for people on OW or
  **ODSP**, on top of (and after) the provincial Assistive Devices Program.
- **Who runs it:** Niagara Region — Social Assistance and Employment Opportunities (the CMSM). Regional.
- **Which municipalities:** all twelve.
- **URL:** `https://www.niagararegion.ca/social-services/discretionary-benefits/health.aspx` —
  **HTTP 200, 14,221 bytes, real body, LOADED-OK.**
- **Disability hook, verbatim:** *"**Eligibility** — Niagara residents receiving Ontario Works or
  **Ontario Disability Support Program** benefits."*
- **The published item list — quoted in full because the specificity IS the value:**
  > "AeroChambers · **Air conditioners for severe asthma, chronic obstructive pulmonary disease or
  > emphysema** · Beds due to a move · Blood pressure monitors · Breast pumps · Cleaning costs to
  > prevent eviction due to hoarding · Contact lenses for adults · **CPAP supplies** · Cribs ·
  > **Electric hospital beds for persons confined to a bed to prevent bedsores** · **Electrical muscle
  > stimulation devices** · Fridges · Glasses for adults · **Hearing aids** · **Home safety items, such
  > as grab bars, bath transfer benches, toilet and shower commodes** · Medical marijuana vaporizer ·
  > **Orthotics** · **Pressure relief mattresses for persons confined to bed to prevent bedsores** ·
  > **Prosthetic appliances** · Replacement of household items and personal effects in emergency
  > situations due to fire or flood · Stoves · **TENS machine** · Utility disconnections"
- **⚠ The ADP interaction — this is a program-interaction row, not just a program row:**
  > "**The Assistive Devices Program must be used first for all eligible items.** If you're receiving
  > Ontario Works, you may qualify to receive the remaining balance."
  **ADP is first payer; this covers the balance.** Note the asymmetry in the source's own wording: the
  eligibility line says OW **or ODSP**, but the ADP-balance sentence says only *"If you're receiving
  Ontario Works."* **I am not smoothing that over** — whether an ODSP recipient can claim the ADP
  co-payment balance here is genuinely unclear from the page and needs a call to 905-641-9960 ext. 6072.
  It matters a great deal: the ADP 25% co-payment on a wheelchair or a prosthesis is the exact expense
  families cannot cover. ADP's own line is given on the page: **1-800-268-6021**.
- **⚠ Approval must precede purchase:** *"Applications for financial assistance must be approved by
  Niagara Region **before purchasing** an item or service."* Same trap as the transit pass — buy first
  and you get nothing.
- **What you need:** *"One estimate outlining the cost for each item or service requested"* and
  *"**Medical verification (letter) to support requests for medical necessities**"*.
- **How to apply:** the online **Discretionary Benefits Portal** (needs a valid email; lets you upload
  documents, track status and **apply for multiple items in one application**) · phone
  **905-641-9960 ext. 6072** · fax **905-984-8760** · post to the **Ontario Works Discretionary Benefit
  Team, 234 Bunting Rd., St. Catharines, L2R 6Z4**. *"If you're receiving Ontario Works benefits,
  contact your casemanager directly to request health benefits."*
  ⚠ **Fax discrepancy, both sides quoted:** the **Health** page gives fax **905-984-8760**; the
  **Transit Benefit Pass** page gives fax **905-984-6759** for the same "Ontario Works Discretionary
  Benefit Team". Two different faxes for one team. Match the fax to the benefit you are applying for.
- **Ages:** not stated — no age limit published.
- **Confidence: high** on existence, list and route; **medium** on the OW-vs-ODSP ADP-balance question,
  which is flagged above rather than resolved.
- **Already carried?** **No.** `grep -i` over `data/local_resources.csv` and `data/programs.csv`
  returns **0** hits for "Niagara Transit", "nrtransit", "Benefit Pass", "Voyago", "microtransit" and
  "Chair-A-Van". The only Niagara-token rows are Hamilton-based bodies whose catchment reaches Niagara
  (`loc_dsohnr`, `loc_passport_hn`, `loc_oh_athome_hnhb`, `loc_bethesda`, `loc_karis`,
  `loc_211_central_south`, `loc_cschn_hamilton`, and similar). **No municipal or regional Niagara
  programme of any kind is carried today.** Everything in this file is new.

## ⭐ NEW ROW — Niagara Region Utility Benefits (and the regional answer to "water/utility relief")
`https://www.niagararegion.ca/social-services/discretionary-benefits/utilities.aspx` — **HTTP 200,
16,680 bytes, real body, LOADED-OK.** This answers the sweep's water/utility-relief question at the
**regional** tier for all twelve municipalities, which matters because the municipal answers Phase A
found (Fort Erie SURF, Welland's water rebate) are **seniors-only** and therefore mostly outside V1's
0–65 band, whereas this one has an explicit ODSP door.
- **Eligibility, verbatim:** *"You may be eligible for utility benefits if you're a Niagara resident
  who is receiving: Ontario Works · **Ontario Disability Support Program benefits** · Low-income"*
- **Assessed as one intake:** *"individuals will be assessed for **all** utility relief benefits that
  they may qualify for"* — one application, four programmes:
  - **Low-Income Energy Assistance Program (LEAP)** — up to **$650** emergency assistance for
    electricity (**$780 if the home is heated electrically**) and **$500** for natural gas.
  - **Niagara Emergency Energy Fund** — arrears to prevent disconnection, **up to $2,000 per utility,
    once every 24 months.**
  - **OW/ODSP Discretionary Benefits** — *"**Discretionary Benefits may also help with water
    disconnection costs.**"* (Water is otherwise absent from every utility programme in the province;
    this sentence is the whole answer for a family facing a water shut-off.)
  - **Ontario Electricity Support Program (OESP)** — an ongoing monthly bill reduction.
- **What you need:** a **current bill and a disconnection notice in your name**, and confirmation of
  arrears owing. If not on OW/ODSP, add one piece of ID per household member and income verification
  plus current bank statements for everyone 18+.
  ⚠ **The disconnection-notice requirement is a real gate** — this is arrears relief, not bill help;
  a family that has not yet been threatened with disconnection does not qualify under this door.
- **Apply:** the Discretionary Benefits Portal online, or **905-641-9960 ext. 6072**.
- Also signposted: **Enbridge Home Winterproofing Program** and the **Save on Energy Affordability
  Program**.
- **Confidence: high.** **Already carried?** No.

## ⭐ Phase A's open item #6 SETTLED — the Niagara Kids Benefit end date, first-party
Phase A: *"reporting says it ended 31 Dec 2023, but **no first-party dated wind-down notice was found**
— treat 'no regional recreation subsidy' as MEDIUM confidence."*
I found the Region's own notice. It is in the **served HTML of the Utility Benefits page**, as a
banner that has since been **commented out**:
> `<!--	<p class="warning_cancellation">The Niagara Kids Benefit ends Dec. 31, 2023.</p> -->`

**Provenance stated exactly, because it matters:** this is **not visible to a user today** — it is a
retired banner still present in the source. But it is **authored by Niagara Region**, it is
first-party, and it states the date, which is precisely what Phase A could not find. It corroborates
the secondary reporting Phase A had. **Upgrade "there is no regional recreation subsidy in Niagara"
from MEDIUM to HIGH confidence**, sourced as a Region-authored wind-down notice recovered from page
source, not as a live statement. The consequence stands: **recreation fee assistance in Niagara is
municipal only, and only three of twelve municipalities have any.**

### ⚠ A NEW measured extraction trap — pass this to the other W1 areas
Niagara Region's CMS leaves retired banners in the HTML as **comments**. A text extractor that strips
tags but **not** `<!-- -->` blocks will surface a retired banner as live page copy. It caught me three
times in one session: a COVID-19 service-disruption notice and a "Due to winter weather" banner both
rendered into my text dump in **August**, and I was about to record the Region's pages as stale.
**They are not stale — the banners are commented out and correctly hidden.**
This is the mirror image of the accordion trap and it is more dangerous, because it manufactures a
*false staleness finding* rather than hiding a real programme. **Strip HTML comments before extracting,
then re-read the raw source deliberately when you want the retired notices** — which, as the Kids
Benefit shows, are sometimes the most valuable thing on the page. Detection: `grep` the raw HTML for
the phrase and look at the surrounding bytes for `<!--`.

---

# PART 4 — the Voyago contract expiry: HUNTED, NOT FOUND, and how to write about it

⚠ **The specialized-transit operating contract term ends 31 AUGUST 2026 — ten days from this pass.**

**What is established first-party or near-first-party:** the NTC Specialty Service Contract Award
Report (`pub-ntc.escribemeetings.com/filestream.ashx?DocumentId=275`, cited by Phase A and
corroborated in three independent searches this pass) awarded a **26-month** contract to **Voyago
(Transdev Canada)** — highest-scoring of seven bidders — at **$14,975,908 incl. 13% HST**, for
**1 July 2024 – 31 August 2026**, **with an option to extend the term for one year.** It consolidated
the former BTS, BTS-FAST, Regional Limousine and Coventry contracts.

**What I looked for and did not find — methods named:**
1. `https://pub-ntc.escribemeetings.com/?Year=2026` — **HTTP 200, 42,581 bytes, real body.** The
   portal reports **only 3 NTC meetings in 2026** (against 12 in 2025 and 14 in 2024). The meeting
   list itself renders via ASP.NET `__doPostBack` and **the calendar view returned no agenda links to
   a plain GET**, so I could not enumerate 2026 agenda items without driving the widget.
2. `https://www.nrtransit.ca/news/` — **HTTP 200, 11,854 bytes, real.** 78 news items, 9 per page.
   **The most recent item is 31 July 2026** ("The Future of Transit in Grimsby"). Nothing about a
   contract, a re-tender, an operator change, or any service change after 31 August.
3. `https://www.nrtransit.ca/service-alerts/` — **HTTP 200, 8,467 bytes, real.** Three live alerts,
   newest 31 July 2026. **No August 2026 alert of any kind.**
4. `https://www.nrtransit.ca/spring-2026/` — **HTTP 200, 15,467 bytes, real.** A full service-change
   briefing covering Route 751, the Niagara Falls NT+ expansion and customer-service changes. It
   states plainly: *"**Niagara Transit Plus (specialized) is not being replaced.** Niagara Transit Plus
   (specialized) will continue to provide door-to-door service for customers who are registered and
   eligible. **If you use specialized transit today, your service and eligibility are not changing.**"*
   — but it is a *spring* document and does not speak to the contract term.
5. Three WebSearches (all with "Ontario" appended) for an extension, re-award or 2026 procurement.
   Every one returned the same May 2024 award and **nothing later**.
6. `https://niagararegion.bidsandtenders.ca/Module/Tenders/en` via WebFetch — the bid table is a
   dynamic element that does not render to a fetch; **no transit-operations tender was visible**.
   Not a negative result, a failed read.

**Assessment.** Continuity is **likely** — the one-year extension option exists in the awarded
contract, the operator is still named in a **10 February 2026** first-party notice ("Niagara Transit
Plus will permit the use of Child Restraint Systems on its **Voyago** service"), the spring 2026
briefing says specialized service is not changing, and an operator that publishes a notice for a
three-day festival detour has published nothing about a service ending in ten days. **But no extension
or re-award notice exists that I could find, and absence of a notice is not a notice.**

## ⚠ HOW TO WRITE THIS — the phrasing rule, restated because it has burned this project before
A row that told a family in August that a still-existing pass **"ENDED on August 31"** was caught only
by a gate's hand read. **Whatever we publish about Niagara specialized transit must read true in BOTH
windows — before and after 31 August 2026.**
- ✅ SAFE: *"Niagara Transit Plus specialized transit runs across all twelve Niagara municipalities."*
- ✅ SAFE: *"The contract that operates it runs to 31 August 2026 and carries a one-year extension
  option; check for current service before relying on a date."*
- ✅ SAFE: *"…is up for renewal on 31 August 2026."*
- ❌ **NEVER**: *"…ended on 31 August 2026"* · *"…ends this month"* · *"service will stop"* ·
  any past-tense or terminal framing.
- ❌ **NEVER name Voyago to a family.** The contractor is an internal fact. The service is
  **Niagara Transit Plus (NT+)** and the number is **1-833-678-5463**.
- ⏰ **RE-CHECK TRIGGER: on or after 1 September 2026**, re-read `nrtransit.ca/news/` and
  `nrtransit.ca/service-alerts/`. If the contract changed hands, an operator change surfaces there
  first. **This should be logged as an event trigger on the Layer 1 freshness commitment, not left to
  the quarterly cycle.**

---

# PART 5 — the registries: Niagara Regional Police, all twelve municipalities
The sweep list asked for "any vulnerable-person or special-needs registry run by the municipality, its
fire service or Niagara Regional Police." The municipal and fire legs sit with my two sub-agents. **The
NRPS leg is mine and it produced three rows.** NRPS polices all twelve municipalities, so these are
region-wide.

**Method note:** `https://www.niagarapolice.ca/en/index.aspx` **301s** and `/en/sitemap.aspx` **404s**
(both carrying 47,776 bytes of chrome — Niagara's status-code-is-uninformative pattern again). The way
in is **`https://www.niagarapolice.ca/sitemap.xml` — HTTP 200, 70,158 bytes, a REAL sitemap with
`<lastmod>` dates (site root `2026-08-10`), 296 URLs.** I enumerated it rather than searching it.

## ⭐ NEW ROW — Vulnerable Persons Registry (Niagara Regional Police / MedicAlert Connect Protect)
- **What it is:** a registry that gives NRPS 24/7 access to a vulnerable person's vital information,
  run for the police by the Canadian MedicAlert Foundation.
- **Who runs it:** Niagara Regional Police Service, delivered by MedicAlert (charitable non-profit).
  Regional / police tier.
- **Which municipalities:** all twelve.
- **URL:** `https://www.niagarapolice.ca/what-we-do/communications-unit/vulnerable-persons-registry-medicalert/`
  — **HTTP 200, 83,068 bytes, LOADED-OK.**
- **Disability hook, verbatim:** *"In early 2017, a review of the **Autism Registry** was conducted…
  It was agreed the Registry should be changed to a 'Vulnerable Persons Registry' to represent a
  broader base of individuals."* MedicAlert *"formed a partnership with the **Alzheimer Society of
  Canada**, effectively taking over control of their **Wandering Patient Registry**. They also have an
  agreement with **Autism Canada** and in 2015 expanded to include a partnership with the Bissell
  Centre which is the largest **FASD (Fetal Alcohol Syndrome Disorders)** Centre in Canada."*
  **Autism, dementia and FASD are the named populations.** Niagara's registry began life as an autism
  registry — that lineage is the disability hook and it is stated first-party.
- **⚠ Cost / value — THIS ONE IS NOT FREE, and that is the finding.** *"'Medic Alert' has a fee of
  **$60 a year**."* Every comparable registry this project carries elsewhere is free.
  **A $60 annual fee is a real barrier for an ODSP household and must be published, not omitted.**
- **⚠ The renewal cliff:** *"**Annual registration is required**… If a renewal form is not received,
  **the registrant will be removed** from the MedicAlert registry."* A family that misses a renewal is
  silently dropped — the failure mode is invisible until the emergency.
- **What you get:** a MedicAlert bracelet with a unique ID and *"a 24 hour emergency hotline staffed
  with medically trained specialists ready to assist in **140 languages**. This number can be called by
  anyone including the public, police, fire or paramedics."*
- **How to apply:** complete the MedicAlert *"member statement"* enrollment document; a face-only photo
  (passport or school-picture style) may be attached; sign the consent. Withdrawal at any time via the
  online **MedicAlert Registry Withdrawal Form**.
- **Ages:** not stated; no age limit published.
- **Confidence: high** on content and route; **medium** on the $60 figure remaining current (the page
  carries no date and the narrative is written from 2017).
- **⚠ Already carried? — the pattern IS carried, this instance is NOT.** `grep -i` shows the project
  already holds **`prog_tps_vulnerable_person_registry`** (Toronto Police Service),
  **`prog_hrps_vulnerable_person_registry`** (Halton Regional Police Service) and
  **`prog_yrp_vulnerable_person_registry`** (York Regional Police). **There is no NRPS row.** This is
  a new instance of a shape we already model — so it should be authored to match those three, not
  invented fresh, and the **$60 fee is the field most likely to differ from them.** Flagging that
  explicitly because the measured duplicate-authoring defect on this project runs at ~18%.

## ⭐ NEW ROW — Project Lifesaver (Niagara Regional Police / SARN)
- **What it is:** a radio-tracking wristband plus a police search-and-rescue response for a person who
  wanders because of a cognitive condition.
- **Who runs it:** NRPS with **SARN (Search and Rescue Niagara)**; equipment from Project Lifesaver
  International. Regional / police tier.
- **Which municipalities:** all twelve.
- **URL:** `https://www.niagarapolice.ca/community/project-lifesaver/` — **HTTP 200, 64,645 bytes,
  LOADED-OK.**
- **Disability hook, verbatim:** *"combines radio technology with a coordinated police response to
  locate wandering and disoriented loved ones due to **Alzheimer's, autism or other conditions or
  disorders**."*
- **⚠ The eligibility filter, verbatim — read it before referring anyone:** *"This program applies to
  those who **have a history of wandering** or who **a physician has indicated may wander** because of
  a cognitive disability or impairment (**and not related to interpersonal, parental, familial, child
  care or caregiver issues**)."* That closing exclusion is doing real work: it rules out a child who
  runs away for family reasons rather than because of a cognitive impairment. A referral that ignores
  it sends a family to a refusal.
- **How it works:** a one-ounce battery-operated wristband transmitting an FM signal **every second,
  24 hours a day**; when a caregiver reports the person missing, an NRPS Search and Rescue team
  responds with a mobile tracking system.
- **How to apply:** **contact Project Lifesaver directly, not the police switchboard** —
  **SARN / Project Lifesaver, 905-734-5614, projectlifesaverniagara@gmail.com** (a Facebook page is
  also linked). **Cost is NOT published** — an open item, and it matters.
- **Confidence: high** on existence, mechanism and contact; **low** on cost (unpublished).
- **⚠ Already carried? — pattern carried, instance NOT.** `grep -i "Project Lifesaver"` returns
  **`prog_yrp_project_lifesaver`** (York Regional Police). **No NRPS row.** Same de-duplication note
  as above: author the Niagara instance to match the York row's shape.

## COAST Niagara — confirmed first-party, with the operating detail Phase A did not have
Phase A found the number **1-866-550-5205** on DSOHNR's contact page and flagged it as a Niagara
resource we do not carry. I confirmed it at source and it comes with limits that change the advice.
- **URL:** `https://www.niagarapolice.ca/what-we-do/community-safety/coast/` — **HTTP 200, 81,081
  bytes, LOADED-OK.**
- *"The Niagara Regional Police Service **Crisis Outreach and Support Team (COAST)** provide outreach
  and support to Niagara residents who are in crisis with mental health issues. The team is comprised
  of health care professionals and Niagara Regional Police Officers…"* Operational since **November
  2011**; two plain-clothes officers currently assigned.
- **⚠ The hours are the finding.** *"**The Crisis Line is manned 24 hours a day, 7 days a week. The
  mobile team works Monday to Saturday - noon to midnight and Sunday - noon to 8 pm.**"*
  **The line is 24/7; the team that comes to you is not.** Outside those windows a caller gets phone
  support only.
- **⚠ And the scope limit, verbatim:** *"The COAST Unit responds to calls involving mental health
  crisis that are **not deemed to be an emergency**… **This is not a rapid-response service. For life
  threatening emergencies please call 9-1-1.**"* Publishing COAST as "the crisis number" without that
  sentence would be dangerous.
- **How it works:** you call the **Niagara Crisis Line, 1-866-550-5205** (24/7); a qualified health
  professional assesses; if needed the mobile team attends **in an unmarked police cruiser**, does an
  on-site mental-health assessment and connects the person to community programs. *"This support
  extends to both the client and their families."*
- The page itself names **Pathstone Mental Health** and **Alzheimer Society Niagara Region** as
  partners — independently corroborating Phase A's flag that **Pathstone is Niagara's child/youth
  mental-health lead and is not carried** (`grep -i pathstone` over `data/` returns **nothing**).
- **Already carried?** No NRPS/Niagara COAST row. The project carries **`loc_coast_halton`**; same
  pattern, different service, different catchment — a new instance, not a duplicate.

## ⭐ A per-municipality affordance from the NRPS district structure
Every NRPS page footer carries the district directory. It is a genuine per-municipality routing table
and it maps the twelve onto **six** districts (there is no 4 or 7 District):

| district | municipalities | number |
|---|---|---|
| **1 District** | St. Catharines & Thorold | 905-688-4111 ext. 1024233 |
| **2 District** | Niagara Falls & Niagara-on-the-Lake | 905-688-4111 ext. 1022200 |
| **3 District** | Welland & Pelham | 905-688-4111 ext. 1023300 |
| **5 District** | Fort Erie | **905-871-2300** |
| **6 District** | Port Colborne & Wainfleet | **905-735-7811** |
| **8 District** | **Grimsby, Lincoln & West Lincoln** | **905-945-2211** |
NRPS Headquarters: **5700 Valley Way, Niagara Falls, ON L2E 1X8**, 905-688-4111.
**Note the west end again:** Grimsby, Lincoln and West Lincoln share a *separate local number*
(905-945-2211) rather than an extension off the headquarters line — the same telephone-exchange split
Phase A found on the DSBN contact page (905-563-0909 for free local calling from Grimsby and West
Lincoln). **Three unrelated regional bodies — the school board, the police service and the CMSM — all
treat west Niagara as a separate access region.** That is now a triangulated structural fact, not an
observation about one page.

---

# PART 6 — two more embedded data sources, and a CORRECTION TO MY OWN PART 1

Both of the remaining per-municipality gaps turned out to be map widgets. The same technique that
opened the microtransit question opened these: **the answer is in the embed, not on the page.**

## ⭐ Phase A open items #2 and #5, both SETTLED — from the specialized zone map's KML
The "Interactive Specialized Zone Map" on `/specialized-transit/` is a **Google My Maps** embed:
`src="https://www.google.com/maps/d/u/0/embed?mid=1pxOBfMig_vzcw--DsraFivw6XBh2Xfo…"`.
Google My Maps serves its underlying data as KML:
`https://www.google.com/maps/d/kml?mid=1pxOBfMig_vzcw--DsraFivw6XBh2Xfo&forcekml=1`
— **HTTP 200, 117,612 bytes, valid KML**, `<name>Specialized Transit</name>`,
`<description>Niagara Transit's Specialized zones</description>`, folder `SpecializedZones`.

**The map has SIX zones, and their names are the answer:**
| KML placemark | |
|---|---|
| **NRT Specialized Transit** | the region-wide inter-municipal zone |
| **Welland \| WellTrans** | Welland |
| **St. Catharines \| Paratransit** | St. Catharines |
| **Niagara Falls \| Chair-a-Van** | Niagara Falls |
| **Thorold \| Paratransit** | Thorold |
| **Fort Erie FAST** | Fort Erie |

### This explains the seven exclusions completely — they are not a rule, they are a residue
The five municipality-named zones are **exactly** the five municipalities that can travel within
themselves. Every one of those five is a pre-consolidation **municipal** specialized service:
WellTrans, St. Catharines Paratransit, Chair-A-Van (Niagara Falls, taken over from St. John Ambulance
in March 2024 after 45 years), Thorold Paratransit and Fort Erie FAST. **The other seven never had a
municipal specialized service of their own** — they only ever had the regional inter-municipal layer,
which by design carries people *between* municipalities rather than *within* one.

So the specialized page's *"a unique provider serves each area"* sentence is a **legacy artifact**, and
the seven "You cannot travel within X" sentences are the visible edge of what got consolidated, not an
arbitrary entitlement rule. That is the explanation Phase A wanted and could not get, and it makes the
answer to a Grimsby family coherent rather than baffling: *there was never an in-town specialized
service in Grimsby to consolidate; the in-town service you have is microtransit.*

### **Phase A open item #5 answered: yes, "Chair-A-Van" survives.**
Phase A asked *"whether 'Chair-A-Van' survives as an internal name (no explicit retirement notice
found)."* **It does — as a live zone label on Niagara Transit's own published specialized-transit map**,
alongside WellTrans, Thorold Paratransit, St. Catharines Paratransit and Fort Erie FAST.

⚠ **But do NOT publish any of these names to a family.** They are internal zone labels retained after
the **12 March 2025** rebrand to "Niagara Transit". A family who phones asking for "Chair-A-Van" is
using a name the front line may no longer route on. **The service is Niagara Transit Plus (NT+) and
the number is 1-833-678-5463, option 1.** These five names are useful to us for *recognition* — when a
caregiver or an older document says "WellTrans" or "Chair-A-Van", we now know exactly what they mean
and can map it to the current service. That is a real answer-quality gain and it is the right use of
this find. **Phase A open item #2 ("the identity of the unique provider per municipality") is still
NOT answered** — these are legacy *service* names, not the names of twelve current operators, and no
current operator is named per municipality anywhere.

## ⚠⚠ CORRECTION TO MY OWN PART 1 — the Transit Benefit Pass outlets
**In Part 1 I wrote that collection requires travelling to one of only two terminals, and framed that
as a west-Niagara exclusion. That is only half right and I am correcting it here rather than editing
it away.**

The Benefit Pass page's outlet list is an **Elfsight Store Locator** widget, explicitly labelled in the
source `<!-- Elfsight Store Locator | Transit Benefit Pass Outlets -->` inside
`<div id="transit-benefit-pass-outlets">`. Its data comes from
`https://core.service.elfsight.com/p/boot/?w=0c5fb76f-14cb-471d-869e-cd100e6b14b9`
— **HTTP 200, 6,641 bytes of JSON, app `store-locator`, 10 locations.**

**The ten Transit Benefit Pass outlets:**
| outlet | address | municipality |
|---|---|---|
| Niagara Transit – St Catharines Downtown Terminal | 70 Carlisle St | St. Catharines |
| Welland Transit | 160 E Main St | Welland |
| Niagara Falls City Hall | 4310 Queen St | Niagara Falls |
| MacBain Community Centre | 7150 Montrose Rd | Niagara Falls |
| Niagara-on-the-Lake Community Centre | 14 Anderson Ln | Niagara-on-the-Lake |
| Port Colborne City Hall | 66 Charlotte St | Port Colborne |
| Meridian Community Centre | 100 Meridian Wy, Fonthill | Pelham |
| Township of Wainfleet | 31940 ON-3 | Wainfleet |
| Township of West Lincoln | 318 Canborough St, Smithville | West Lincoln |
| Fort Erie Town Hall | 1 Municipal Centre Dr | Fort Erie |

**What I got wrong and what is actually true:**
- ❌ My Part 1 framing — "two terminals for twelve municipalities" as the collection story — **applies
  only to Option A**, the Transit-app entitlement, which the page really does restrict to
  *"either St. Catharines Bus Terminal or Welland Bus Terminal."*
- ✅ **Option B, the physical pass, has ten outlets across NINE municipalities**, including three rural
  ones I had implied were excluded: **Pelham, Wainfleet and West Lincoln can all buy the subsidised
  pass at their own municipal building.** That is materially better than I first wrote and a family
  deserves the better answer.
- ⚠ **The real gap is narrower and sharper: Grimsby, Lincoln and Thorold have NO Transit Benefit Pass
  outlet.** For Grimsby and Lincoln that stacks on top of no OW counter, no fixed route and no in-town
  specialized transit — **so the two west-end municipalities that most need the subsidy are the two
  that must leave town to collect it, every month, under Option B.** (Thorold is a much softer case:
  fixed-route network, in-town specialized transit, and St. Catharines is adjacent.)
- The monthly repetition still bites: *"Only the verified individual can purchase the pass in person.
  Customers must bring accepted verification documents and a valid ID **for each purchase**."*

## The 94 general fare outlets — and why the contrast matters
The **Fares** page carries a *different* Elfsight widget
(`w=9c0be2f3-c55a-44be-b3e8-0716fd7bc2bf`, **HTTP 200, 24,979 bytes**) — "Where To Buy Transit Fare" —
with **94 locations covering all twelve municipalities**, mostly Avondale Food Stores plus Shoppers
Drug Mart, Gale's Gas Bars, Zehrs, Big Bee, Seaway Mall, Niagara Pen Centre and municipal buildings.
**Grimsby and Lincoln, which have no Benefit Pass outlet, DO have general fare outlets** — Grimsby
Livingston Activity Centre (18 Livingston Ave), and in Lincoln the Town Administration Offices
(4800 S Service Rd, Beamsville), Fleming Memorial Arena (5020 Serena Dr, Beamsville) and the
Lincoln Pelham Public Library – Moses F. Rittenhouse Branch (4080 John Charles Blvd, Vineland).

**The contrast is the finding: a full-price pass can be bought in every municipality in Niagara; the
subsidised pass cannot.** 94 outlets for $100, ten outlets for $50. That is the shape of the
access cost, stated precisely, and it is the kind of thing only a side-by-side read of two widgets
surfaces. **Confidence: high** — both lists come from the widgets the live pages actually render, and
the Benefit Pass widget is labelled as such in the source comment.

### Method note worth propagating
Three of the highest-value findings in this modality — the microtransit zone entitlements, the legacy
specialized-service names, and the two outlet lists — were **invisible to every form of page-text
extraction** and sat in embedded widgets. The pattern that worked, in order:
1. `grep -oiE '(src|data-src)="[^"]{10,200}"'` on the raw HTML, filtering out images/CSS/JS libs.
2. Recognise the widget vendor from the surviving URLs — an **iframe** to a content host, a
   **Google My Maps `mid=`**, an **`elfsight-app-<uuid>` div**.
3. Fetch the vendor's data endpoint directly, with a `Referer` set to the embedding page:
   the iframe URL itself · `google.com/maps/d/kml?mid=<mid>&forcekml=1` ·
   `core.service.elfsight.com/p/boot/?w=<uuid>`.
4. **Read the widget's own rendering code before interpreting its data**, so the semantics are the
   source's and not yours.
**Any municipal or transit site with a "find a location near you" map is hiding a structured list.**

---

# PART 7 — the regional accessibility desk (small, but it is the named human)
`https://www.niagararegion.ca/living/accessibility/default.aspx` — **HTTP 200, 15,902 bytes, real body**
(`cmp` vs the 404 control: DIFFERENT). Phase A enumerated this URL but did not mine it.
- **Niagara Region Accessibility Advisor — Tammy Dumas**, **905-980-6000 ext. 3252**,
  toll-free 1-800-263-7215, **Bell relay 1-800-855-0511**, with an email contact form.
- **2024–2029 Multi-Year Accessibility Plan** (with 2024 status updates), under AODA and the IASR —
  a dated, current instrument, refreshed every five years.
- A regional **Accessibility Advisory Committee** page exists as a sibling.
- Not a benefit and not a row on its own, but it is **the named accessibility contact at the CMSM
  tier for all twelve municipalities**, and per this project's convention we prefer the role and the
  extension over the individual, since the name will churn. Carry as
  *"Niagara Region Accessibility Advisor, 905-980-6000 ext. 3252."*
