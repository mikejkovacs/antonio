# Waterloo — modality 09_axes_gapclose — the three unswept axes

STATUS: **IN PROGRESS** (2026-08-21). Parent agent model: **Opus** (claude-opus-5).
Scope: exactly the three axes `08_axes.md`'s eighteen-axis table named as GAPS —
**Axis 3 EarlyON specialized developmental streams** (parent, this file) ·
**Axis 6 home-delivered meals** (sub-agent A, `09_axes_gapclose_subA.md`) ·
**Axis 15 food security with a disability hook** (sub-agent B, `09_axes_gapclose_subB.md`).
Sub-agents: 2, one level deep, **both Opus, both declared** in `09_axes_gapclose_hunt.md`.

---

# AXIS 3 — EarlyON SPECIALIZED DEVELOPMENTAL STREAMS

## What the gap actually was, and what closes it

`08_axes.md` recorded the axis honestly: the generic EarlyON layer and the named provincial
streams **are** covered (`03_cmsm_subB_children.md`), but *"which specialized developmental /
infant-development / preschool-speech streams run INSIDE OR ALONGSIDE a NAMED Waterloo EarlyON
site, and at which addresses"* had never been asked. **The assigned method — enumerate the
OPERATORS from the funder, then check each one — is what produced everything below.** It found a
third operator the funder does not name, two active sites the directory does not list, and a
disability-specific programme running inside EarlyON that the pool held only as an undated
lead off a school-board committee minute.

---

## ⭐⭐⭐ FINDING 1 — THE OPERATOR SET IS THREE, NOT TWO. **Cambridge Family Early Years Centre is a separate charity operating EarlyON | Water Street, and the Region's own page does not name it.**

**Both sides quoted, per the correction rule.**

- **What the funder publishes** — Region of Waterloo, `…/children-and-youth/earlyon-child-and-family-centres/` (**LOADED-OK**, 200, 220,020 bytes raw, `curl --compressed`), verbatim and complete:
  > *"**The YMCA of Three Rivers leads the delivery of EarlyONs in Waterloo Region. Anishnabeg Outreach operates the Indigenous-led Child and Family Centre**."*
  That is the entire operator statement. The Region's page publishes **no site list of its own** — it links out to `earlyyearsinfo.ca` and to Anishnabeg Outreach.
- **What the third operator publishes about itself** — Cambridge Family Early Years Centre, `/about/` (**LOADED-OK**, `modified` **2026-07-06**), verbatim:
  > *"**EarlyON | Water Street** — We are an **EarlyON Child and Family Centre program site**."*
  > *"We are funded by the **Ontario Ministry of Education through the Region of Waterloo**."*
  > *"We are also a **charitable organization #11909 4639**."*
- ⚑ **Why this matters and why it is a finding, not pedantry:** *"leads the delivery"* is a sentence about a lead agency, and a reader — human or grep — takes it to mean the YMCA runs the sites. **It does not run Water Street.** Water Street is run by a separate registered charity with **its own website, its own phone number, its own drop-in hours, its own charitable number, and — the part that matters for this axis — ITS OWN PAGE FOR EACH SPECIALIZED DEVELOPMENTAL STREAM IT HOSTS.** The operator-level check the axis instruction demanded is the only reason those pages were reached.
- **Contact (from `/about/`):** **105-73 Water Street N, Cambridge, ON** — *"Enter at the back of the building from the upper parking lot!"* · **519-740-8353** · cambridgefamily@bellnet.ca · www.cfeyc.ca
- **Drop-in hours as published:** Mon–Thu 9:00 a.m.–4:00 p.m., Fri 9:00 a.m.–12:00 p.m., **Sat 9:00 a.m.–12:00 p.m.** ⚑ **A Saturday EarlyON is worth carrying on its own** — it is the only one in the region's published hours and it is the slot a working caregiver can actually use.
- **Weather rule, as published:** *"In case of bad weather, we close if the public schools are closed."*
- **URLs:** `http://cfeyc.ca/wordpress/` **LOADED-OK** · `http://cfeyc.ca/wordpress/?rest_route=/wp/v2/pages&per_page=100` **LOADED-OK** (200, 28 pages) · `http://cfeyc.ca/wordpress/index.php/about/` **LOADED-OK**.
  ⚠ **Note the site is `http://` with WordPress in a `/wordpress/` subdirectory and pretty-permalinks off (`index.php/…`).** It is not reachable by guessing `cambridgefamilyearlyyears.ca` or similar.
  ⚠⚠ **THE DOMAIN WAS REACHED FROM A THIRD-PARTY LINK, NOT GUESSED** — it is an `href` on the YMCA's own `earlyyearsinfo.ca/waterloo/earlyon-programs/` page (`href="http://cfeyc.ca/wordpress/"`). This is the area's standing `viamonde.ca` / `wcsonline.ca` rule applied rather than tripped over.
- **Currency evidence:** 28 pages via `wp-json`, of which **17 carry a `modified` date in June or July 2026**; `/in-house-services/` **2026-07-20**; `/about/` **2026-07-06**.
- **Already carried?** `grep -i` for `Cambridge Family Early Years\|cfeyc` in `data/local_resources.csv`, `data/programs.csv` → **0 / 0**. See the hunt record for the pool grep.

---

## ⭐⭐ FINDING 2 — **TWO ACTIVE EarlyON SITES ARE MISSING FROM EVERY LIST IN PLAY, AND ONE OF THEM IS IN A TOWNSHIP**

The task warned the site lists would be stale. They are, and here is the measurement.

- **What the pool carries** — `03_cmsm_subB_children.md`, verbatim: *"**The ELEVEN Waterloo sites**, with township coverage (from earlyyearsinfo.ca/waterloo/locations/, LOADED-OK)"*, then an eleven-row table, and the conclusion *"→ **ALL FOUR TOWNSHIPS have a site.** Woolwich has two (Elmira and Breslau)."*
- **What the live registration system publishes** — **`https://www.keyon.ca/api/site/sitesinfo`** (**LOADED-OK**, 200, **206,361 bytes**, unauthenticated JSON), filtered to `regionId: 68` (Waterloo): **FOURTEEN records, every one `"isActive": true`** — the eleven the directory lists, plus **`Virtual Delivery`**, plus **two physical sites the directory does not list**:

  | siteId | name | address | municipality | phone |
  |---|---|---|---|---|
  | **259** | **EarlyON at Kingsdale Community Centre** | **72 Wilson Avenue, Kitchener N2C 1G5** | **Kitchener** | **(519) 208-5333** |
  | **559** | **EarlyON at St. Jacob's Branch Library** | **29 Queensway Dr., St. Jacobs N0B 2N0** | **WOOLWICH TOWNSHIP** | (519) 741-8585 x3001 |

- ⚑ **THE TOWNSHIP LINE IN THE CARRIED BLOCK IS NOW WRONG IN THE FAMILY'S FAVOUR: Woolwich has THREE EarlyON sites (Elmira · Breslau · St. Jacobs), not two.**
- ⚑ **THE PHONE NUMBER IS THE OPERATOR TELL.** Eleven of the fourteen carry the YMCA's **(519) 741-8585 x3001**. **Exactly two carry (519) 208-5333: `Anishnabeg Outreach EarlyON Child and Family Centre` (id 272) and `EarlyON at Kingsdale Community Centre` (id 259).** On that evidence **Kingsdale is an Anishnabeg-Outreach-operated site, i.e. a SECOND Indigenous-led EarlyON** — and the Region's page says *"Anishnabeg Outreach operates the Indigenous-led Child and Family Centre"*, **singular**. ⚠ **I am recording the phone match as strong evidence and NOT asserting the operator as fact** — see the open items at the foot of this axis.
- **The authority of the source is stated by the operator itself.** `earlyyearsinfo.ca/waterloo/earlyon-programs/` (**LOADED-OK**, `modified` **2026-08-17**), verbatim: *"To view our current EarlyON programs and locations, view our Program Calendars by location at **www.KEyON.ca** … Please note that **the most up-to-date information can always be found at www.KEyON.ca**."* **The directory page says the registration system out-ranks it. The registration system has two more sites.**
- ⚠ **METHOD NOTE — how the API was reached, because it costs zero search budget and generalises.** `www.keyon.ca` is an **Angular SPA** (`<title>KEyON</title>`, 40,086 bytes of shell). The brief's rule *"a JS-only search box is a REST endpoint you have not found yet"* applies directly: `main.27b5e342c415641e.js` (**LOADED-OK**, 102,215 b) contains **`apiUrl:""`** (same-origin) and the literal route strings. `GET /api/site/sitesinfo` and `GET /api/site/getsitesformap` answer **unauthenticated**; **323 sites across 30 `regionId`s — i.e. this is a MULTI-REGION Ontario EarlyON site register, not a Waterloo one.** ⚑ **Recording it for the standing toolkit: `keyon.ca/api/site/sitesinfo` is an EarlyON site register for ~30 Ontario service-system areas, open to plain `curl`.**
  ⚠ **Its programme endpoints are NOT open** — `/api/program/calendar-programs` → **500**, `/api/program/programsearch` (POST) → **412**, `/api/program/kiosk-programs` → **404**, `/api/site/sitedropdown` → **404**. The rest of the API is account-gated and **I did not create an account** (prohibited). **So the per-site programme SCHEDULE is not settled from KEyON** — said plainly rather than rounded up.
- **URLs:** `https://www.keyon.ca/` **LOADED-OK** (⚠ `https://keyon.ca/` without `www` fails TLS: *"tlsv1 unrecognized name"* — the apex has no certificate; **use `www`**) · `https://www.keyon.ca/api/site/sitesinfo` **LOADED-OK** · `https://www.keyon.ca/api/site/getsitesformap` **LOADED-OK** (242,134 b).
- **Already carried?** `Kingsdale` and `St. Jacob's Branch Library` — see the hunt record greps.

---

## ⭐⭐ FINDING 3 — **Kaleidoscope Kids: a disability-specific EarlyON programme, published FIRST-PARTY on the operator's programme list. The pool held it only as an undated lead off a school-board committee minute.**

This is the axis's target shape — a specialized stream **inside** EarlyON — and it is free.

- **What it is:** a free pre-registered EarlyON programme for children with special needs and their families, run with Waterloo Region Family Network.
- **Who runs it:** **EarlyON Waterloo Region (YMCA of Three Rivers)** with **Waterloo Region Family Network (WRFN)** — questions go to WRFN.
- **Disability hook, quoted verbatim from the operator's own programme list:**
  > *"**As special needs families**, life is constantly changing but together we can help each other see that it remains beautiful. Come play, connect, support and be supported as we bring our differences together. **Kaleidoscope Kids is a free pre-registered program for children under 8 years of age and their parent or caring adult. You are encouraged to bring your children with special needs, siblings or come by yourself.**"*
- ⚑ **Read the last clause — it is unusual and it is the useful part: *"or come by yourself."* A caregiver may attend WITHOUT the child.** That is a respite-adjacent affordance and it is not something an EarlyON programme normally offers.
- **Ages:** **under 8** — ⚑ **above the EarlyON 0–6 ceiling.** EarlyON's own definition on the same site is *"children from birth to age six"*; this programme runs to 8. A family with a 7-year-old would be screened out by the generic EarlyON age rule and should not be.
- **Cost:** **free.**
- **How to apply:** *"Registration is required. Register at **www.KEyON.ca**. If you have any questions, please reach out to **info@wrfn.info**."*
- **Which site:** ⚠ **NOT SETTLED — see the open items.** The pool's `06_snowball_subB_seac.md` records it from WRDSB SEAC minutes as *"monthly at the **Oak Creek EarlyON Centre**, register at KEyON.ca"*. **That is a second, independent source naming a site, and it is the one to carry** — but it is a committee minute, not the operator, and the operator's own programme page names no site.
- **Category, as published:** it sits under the operator's own heading **"EarlyON | Waterloo Region Targeted Specialty Programs"** — ⚑ **that heading is itself the finding for this axis: the operator maintains an explicit "targeted specialty" tier and nobody in the sweep had opened it.**
- **URLs:** `https://earlyyearsinfo.ca/waterloo/earlyon-programs/` **LOADED-OK** (200, 100,943 b; `modified` **2026-08-17**).
- **Currency evidence:** the page carrying it was modified **2026-08-17**, four days before this sweep, and the same page publishes **August 2026 printable calendars** for six named sites.
- **Confidence:** **HIGH** that the programme exists, is free, is disability-specific and is registerable; **MEDIUM** on the site and the monthly cadence (single-source, from a minute).
- **Already carried?** See the hunt record — `Kaleidoscope` scores **0 / 0** in `data/`.

---

## FINDING 4 — the full **"Targeted Specialty Programs"** tier, recorded so nobody re-enumerates it

From `earlyyearsinfo.ca/waterloo/earlyon-programs/` (**LOADED-OK**, `modified` 2026-08-17), the operator's own three-tier structure and the complete membership of the two non-generic tiers:

**"EarlyON | Waterloo Region Targeted Specialty Programs"** — Baby Connections (6–12 months, *"provides each family with a take-home kit of resources"*, free Resource Kit) · **Circle of Security Parenting** (*"8-week relationship-based series"*, adults only, *"Limited childminding may be available for children aged 16 months to 6 years at some of the EarlyON locations"*) · Infant Massage (birth–12 months; *"The adult attending and participating in infant massage must be the child's parent or legal guardian"*) · **Kaleidoscope Kids** · Make the Connection 0-1 · Make the Connection 0-3 · Parenting My Baby · Parents and Caregivers in Conversation · **Starting School** (*"3-6 Years – Children must be entering JK/SK in 2026"*, *"Registration for this program is limited to 8 children"*) · Walk With Us.

**"Community Partner Programs"** — **A Hot Meal for Me** *"Offered and Hosted by Cambridge Family Early Years Centre"* · **Community Kitchen** *"Offered and Hosted by Cambridge Family Early Years Centre"* · Preparing for Parenthood (prenatal) · **Sleep and Your New Baby** (*"Region of Waterloo Public Health and Emergency Services and the EarlyON Child and Family Centres in Waterloo Region"*) · **Stories and Stretches** *"Offered by Region of Waterloo Library"* · **Young Parents Connect** *"Co-facilitated with Cambridge Family Early Years Centre"* (under 29; *"We provide bus tickets, healthy recipes, and **food certificates**"*).

⚑ **Three of the six Community Partner Programs are Cambridge Family Early Years Centre's** — which is how the third operator was found at all. ⚑ **Two of them are food programmes** (*A Hot Meal for Me*, *Community Kitchen*) and **Young Parents Connect issues food certificates and bus tickets** — handed to sub-agent B for the food-security axis, though none carries a disability hook.

---

## ⚠⚠ FINDING 5 — **A CROSS-REGION FILTER THAT MANUFACTURES FALSE POSITIVES, and it caught a real one**

`earlyyearsinfo.ca` serves **TWO service-system areas from one site — Waterloo Region AND Stratford / Huron-Perth** (the YMCA of Three Rivers runs both). **Both the programme filter and the on-site-services filter default to "All Regions", so the dropdown lists programmes and partners that do not exist in Waterloo.**

- **The measured instance: "Children's Resource Consultant".** It appears in the **on-site-services filter** alongside the nine real Waterloo partners, it is **not described anywhere in the Waterloo page body**, and it looks exactly like the specialized developmental stream this axis is hunting. **It is Stratford's.** Proof from the `program` post-type sitemap, verbatim slugs: `…/programs/city-of-stratfords-childrens-resource-consultant/` and `…/programs/the-city-of-stratfords-childrens-resource-consultant-<date>/` — **the City of Stratford's**, three dated instances, **none in Waterloo Region**.
- **Same trap, same filter: `smallTalk` and `Kinder Cookers`** are in the on-site-services filter with no Waterloo body text. ⚠ **`smallTalk` is the one that matters** — it reads exactly like a preschool-speech stream, which is a named half of this axis. **I could not confirm it as a Waterloo service and I am not asserting it either way** — see the open items.
- ⚑ **The reusable lesson: a filter dropdown on a multi-region site is NOT a list of that region's services.** The body text and the post-type sitemap are; the dropdown is the union. An agent reading the dropdown would have written "Waterloo EarlyON hosts a Children's Resource Consultant" and been wrong.

---

## FINDING 6 — the SITE-LEVEL layer at **EarlyON | Water Street, Cambridge** — six named services, each on its own page

**This is the axis's actual question answered at one address**, and it exists only because the operator was checked rather than the network. `http://cfeyc.ca/wordpress/index.php/in-house-services/` (**LOADED-OK**, `modified` **2026-07-20**) publishes a six-item **"In House Services"** list, each with its own page:

1. **SNR Collaborative** (`/snr/`, `modified` **2026-06-26**) — *"**Special Needs Resources Collaborative of Waterloo Region**… The SNRC work as partners to support licensed early learning and child care programs in Waterloo Region, working closely with educators, caregivers, families and caring adults to support **all children, regardless of their abilities**, to thrive in their early learning environments."* And the EarlyON-facing half: *"**Drop in to an EarlyON Centre and spend time talking with Early Learning Resource Consultants from Special Needs Resourcing (SNR)!** They will provide valuable resources and talk about ways to support the children in your care, **especially where you have concerns**… Each visit they will also come prepared to share resources through conversation on a topic related to their **monthly newsletter**."*
   ⚑ **This CONFIRMS and LOCALISES the finding `03_cmsm_subB_children.md` reached at network level** — SNR reaches EarlyON as an informal drop-in presence, not as the SNAP-referred tiered service — **and now names an address it happens at.** ⚑ **New detail not in the pool: SNR publishes a MONTHLY NEWSLETTER a family can subscribe to.**
2. **Monarch House** (`/monarch-house/`, `modified` **2026-06-26**) — free developmental screening clinics, *"Board-Certified Behaviour Analysts® and speech-language pathologists"*, *"screening tools such as the **LookSee checklist**"*, 15–30 min, *"The parent or legal guardian must attend the appointment with the child."* ⚑ **Site-level: it runs at Water Street, Cambridge.** Corroborated by the `program` sitemap — **4 dated `monarch-house-screening-clinics` instances**.
3. **Family Resource Coach** (`/in-house-services/family-resource-coach/`, `modified` **2026-06-26**) — WRFN, *"focuses on supporting **all families impacted by special needs: with or without a diagnosis**"*, *"A Waterloo Region Family Network **Family Resource Coach will be onsite at EarlyON locations**. Drop in, ask questions and gain 1:1 support if needed. **No pre-registration required.** **A KEyON account is required to attend the EarlyON location. Accounts can be created on arrival.**"*
   ⚑ **The KEyON-account requirement is a real, undocumented-elsewhere access gate on EVERY EarlyON visit in this region, and the "accounts can be created on arrival" clause is the sentence that stops a family being turned away.** It is worth a row of its own.
4. **EYCC Navigators** — already carried by the pool.
5. **Family Outreach Program** (`/in-house-services/community-outreach-worker/`, `modified` **2026-06-23**) — ⚠ **income-gated, NOT disability-gated**, quoted: *"Are you a family who has children **17 years of age and under**, lives in **Waterloo Region**, and are **living on a low income**? Meet with a Family Outreach Worker…"* Named worker **Marjorie Knight**, text or call **519-498-7633**, **marjoriek@houseoffriendship.org**, `www.familyoutreach.ca`. ⚑ **The email domain is the finding: this is HOUSE OF FRIENDSHIP staff sitting inside an EarlyON centre** — handed to sub-agent B, since House of Friendship is the named head of the food-security provider set. **Under the project's scope rule this is routing knowledge, not a row** (low income, no disability hook).
6. **Clothing Closet** (`modified` 2026-06-23) — *"Help yourself to **FREE** gently used and sometimes new clothing for expectant moms and newborn to size 8 children sizes."* No disability hook; **material aid, recorded as routing knowledge.**

---

## The nine on-site partners at the YMCA-operated sites — re-read fresh, with what the pool did NOT have

`earlyyearsinfo.ca/waterloo/on-site-services/` (**LOADED-OK**, 200, 88,440 b, `modified` **2026-08-18**). `03_cmsm_subB_children.md` already carries seven of these well; **what follows is only what it does not have.**

- ⚠ **The partner list is NINE in the filter and the body describes NINE, but they are not the same nine.** Body: Breastfeeding Buddies · EYCC Navigators · **KidsAbility Intake Appointments** · Monarch House Screening Clinics · Public Health Neighbourhood Nurses · Quick Response Counselling · **Special Needs Resourcing** · **Talk with an EarlyON Professional** · **Waterloo Region Family Network**. Filter: the six overlapping ones plus **Children's Resource Consultant** (Stratford), **Kinder Cookers**, **smallTalk** — and the filter **omits KidsAbility, SNR and WRFN entirely.** ⚑ **Neither surface is complete. An agent driving the filter loses KidsAbility — the single most important one.**
- **New, not in the pool — "Talk with an EarlyON Professional"**, verbatim: *"**Do you have questions about your child's development?** Are you looking for local resources or evidence-based information? … Book a conversation (**mornings, afternoons, and evenings**) with an EarlyON professional… **Appointments will be held at EarlyON locations.** Virtual appointments occur via telephone, Zoom, or Microsoft Teams."* ⚑ **An evening developmental-concern appointment is a genuinely scarce thing for a working caregiver**, and it is bookable without a referral or a diagnosis. Route: 519-741-8585 x3001, earlyyearsinfo@ymcathreerivers.org, or the site chat box.
- **Corroborating the pool on KidsAbility** — the SmartStart Hub designation and the age rule are still published verbatim: *"KidsAbility is a **SmartStart Hub for Waterloo Region** and provides a range of therapy services to children and youth aged **birth to 18 (or until age 21 if attending a publicly funded school in our area)**."* And the caveat the pool correctly flagged: *"**Please note- this is not a therapy assessment.** If your child is already connected with KidsAbility's services… **this appointment will not impact or change the status of your services with KidsAbility**."*

---

## ⚠ AXIS 3 — WHAT IS CLOSED AND WHAT IS NOT. **The axis is CLOSED as an axis; three sub-questions are named open rather than rounded up.**

**CLOSED.** The operator set was enumerated from the funder and each operator was checked; a third operator and two unlisted active sites were found; the operator's own **"Targeted Specialty Programs"** tier was opened and its disability-specific member (**Kaleidoscope Kids**) recovered first-party; the site-level specialized layer at one named address (**Water Street, Cambridge** — SNR, Monarch House, WRFN, Family Outreach) was enumerated; and the network-level on-site layer was re-read against a fresher page than the pool's.

**NOT CLOSED — three named open items. None is an absence.**
1. **`smallTalk` — the preschool-speech half of this axis is NOT settled.** It appears in the on-site-services **filter** with no Waterloo body text and no `program` post-type instance. It may be a Waterloo preschool-speech stream, a Stratford one, or a retired one. **Method that would settle it:** KidsAbility's own site read as a provider surface (it is the region's children's treatment centre and SmartStart Hub, and the likely preschool-speech lead agency), plus `earlyyearsinfo.ca/stratford/on-site-services/` to test the cross-region hypothesis. **I did not reach it.**
2. **Kingsdale's operator is inferred from a shared phone number, not stated.** (519) 208-5333 is Anishnabeg Outreach's number and Kingsdale is the only other site carrying it. **Method that would settle it:** Anishnabeg Outreach's own site (`aocan.org` — recorded NOT LOADED by `03_cmsm_subB_children.md`) and the **HOST**, the City of Kitchener's Kingsdale Community Centre page. ⚠ **Sweeping the host as well as the owner is the measured rule here and I did not get to it.**
3. **A francophone EarlyON operator is neither found nor excluded.** The measured Ottawa shape put the third instance of a specialized stream **in a francophone centre**, so this is the highest-value remaining probe. What exists: **French-immersion and fully-French programmes inside the English sites** — *"Musique et Mouvement… **This is a French Immersion program**"*, and *"**Venez Jouer et Chanter** est un programme **entièrement en français** pour tous les âges… **This is a Francophone program and is offered fully in French**"* — plus **`ON y Va`** and **`Discover French`** in the programme filter. **`ON y Va` is Ontario's francophone EarlyON brand**, and its presence in the filter is a live thread. **No francophone SITE appears among the fourteen `regionId: 68` records.** ⚑ **So the honest statement is: French-language PROGRAMMING inside English EarlyON sites is confirmed; a francophone EarlyON OPERATOR in Waterloo Region is unsettled.** ⚠ This is *"no programme keyed to X"* vs *"no help available"* territory and it is recorded at that grain. Note `08_axes_subC.md` established **Waterloo Region is NOT a designated area under the French Language Services Act**, which makes a designated francophone operator less likely but does not settle it — designation is not a precondition for an ON y Va centre.
