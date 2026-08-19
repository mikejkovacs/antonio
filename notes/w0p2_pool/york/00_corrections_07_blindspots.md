# Corrections proposed by FINDER 07 (named blind spots) — York, W0 Part 2

**Every claim below has been diffed against the row as it actually stands in `data/`, with the
carried field quoted beside my claim.** Per the peer instruction: four correction claims have
already been refuted on this run because the carried row said it better than the correction did.
**Two of mine were refuted the same way and are recorded below as NO-DEFECT rather than dropped.**

**I did not edit anything under `data/`.**

---

## C1. ⭐ `loc_reena` — REAL DEFECT: Antonio carries a York-Region organisation as Toronto-only

**Carried row, quoted from `data/local_resources.csv`:**
> `loc_reena,Reena,Reena,"Reena supports people with developmental disabilities — including complex
> needs, dual diagnosis, autism, and aging — with residential, community, employment, and
> mental-health programs. **It serves Toronto residents from a hub just north of the city.**",
> service_provider,local_on,municipal,**Toronto**,GTA (HQ Vaughan),,,"**927 Clark Avenue West,
> Thornhill, ON L4J 8G6**",905-889-6484,https://www.reena.org/,…,2026-06-03,high,"Major DD provider
> with complex-needs / dual-diagnosis depth; **serves Toronto residents (HQ in Vaughan/Thornhill,
> just north of Toronto)**. CRA charity 108093642 RR0001. info@reena.org. Six-test: HIGH (catchment
> GTA-wide)."`

**The defect:** `serves_municipalities` is **`Toronto`** and the summary says **"It serves Toronto
residents"** — while the row's own `address` field is **927 Clark Avenue West, Thornhill, ON
L4J 8G6**, which is **in Vaughan, York Region**. The `notes` field even contradicts the
`serves_municipalities` field within the same row: *"Six-test: HIGH (catchment **GTA-wide**)"*.
**So the row already knows the catchment is wider than Toronto and the structured field does not
say so.** A York family asking about Reena is currently told it is a Toronto organisation.

**My evidence (independent of the row):**
- MyCommunityHub's provider API registers Reena at **927 Clark Ave West, Thornhill L4J 8G6** —
  the same York-Region address — as a **live** agency (`isLive: True`).
  `https://api.v2.mycommunityhub.ca/api/agencies?pageSize=100` — LOADED-OK.
- Reena's own description on that platform, quoted (URL-decoded from the API's `description` field):
  > *"Reena is a non-profit organization that promotes dignity, individuality, independence, personal
  > growth and community inclusion for **people with diverse abilities** within a framework of Jewish
  > culture and values."* … *"Welcome to Reena's thriving social programs… offering a diverse range
  > of engaging activities throughout the year."*
- **22 live Fall 2026 programmes** with published support-ratio pricing (see extract record 14) —
  ATHLETIC CLUB / COOKING CLUB / SUNDAY FRIENDS CLUB / BEST BUDDIES CLUB / CAFÉ LUNDI, $46–$1,606.50.
- Finder 02 named it once in `02_211index.md` as *"Reena (York presence)"* — **but there is no record
  for it in `02_211index_extract.md`**, so the lead was never worked up.

**Proposed change:** extend `serves_municipalities` to include the York municipalities Reena actually
serves and rewrite the summary sentence *"It serves Toronto residents from a hub just north of the
city"* — which is backwards, since the hub **is** the service area for York families.
⚠ **Do NOT set all nine municipalities from my evidence.** I did not load `reena.org` and cannot
state Reena's catchment in its own words. **The verifier should read reena.org's own service-area
prose before choosing the municipality list.**
**Confidence: HIGH that the row is wrong. MEDIUM on what the correct list is.**
**Status: VERIFIED-AGAINST-ROW.**

---

## C2. `loc_dso_central_east` — DEPTH, three fields the row does not carry

⚠ **Status: UNVERIFIED-AGAINST-ROW.** I grepped `data/local_resources.csv` for the resource_id and
confirmed the row exists, but I did **not** print and diff its `phone`, `address` and `notes` fields.
The verifier must check each item below is genuinely absent before applying it.

From `https://www.dsontario.ca/agencies/dso-central-east` — **LOADED-OK**, page *"Revised May 28,
2025"*, site footer "©2026":
1. **TTY 905-898-1609** — a real accessibility fact for our population; the inventory does not list a
   TTY number for this body.
2. **Catchment in DSO's own words, quoted:** *"We serve **Port Severn · York · Kawartha Lakes ·
   Simcoe · Peterborough · Northumberland · Haliburton · Durham**"* — eight areas, confirmed a second
   time on `/find-your-area-dso` (*"Revised June 17, 2026"*). **This spans two W0P2 sweep areas
   (York and Simcoe).**
3. **Compliance status as currency evidence, quoted:** *"**DSO CER was found to be in compliance with
   Ontario Regulation 299/10 of SIPDDA (Quality Assurance Measures)** and/or policy directives
   applicable to MCCSS-funded services"*, with a linked compliance letter. An unusually strong and
   citable "this body is operating properly today" fact.
4. Also confirmed: fax **905-952-2077**, phones **1-855-277-2121 / 905-953-0796**,
   `dsocentraleast@yssn.ca`, Mon–Fri 8:30am–4:30pm, **240 Edward St., Unit 3, Aurora, ON L4G 3S9**.

**⭐ A cross-row observation worth carrying somewhere:** **240 Edward Street, Aurora holds three
major York bodies** — DSO Central East (Unit 3), YSSN (Unit 3, per orchestrator B3/B5) and **CHATS
(Suite 1)**. York's DSO, its Passport agency, its Streamlined Access intake and its Meals on Wheels
operator are in one building. That is a genuinely useful thing to be able to tell a caregiver.

---

## C3. `loc_loft_community_services` — DEPTH: the York programme has a NAME

The orchestrator (B4) established from LOFT's own site that **York applications route via YSSN
Streamlined Access, not The Access Point** — and flagged that our row's routing sentence is wrong for
York. **I have an independent third confirmation, and it adds the programme name B4 did not have.**

Ontario Health atHome's directory carries a record titled:
> **"LOFT Community Services — York Region And South Simcoe Supportive Housing — Residential
> Program — **Crosslinks**"** (`centralhealthline.ca/displayService.aspx?id=199829`)

Found in the enumeration `listServices.aspx?id=10664&region=YorkRegion` — **LOADED-OK**.
⚠ **I did not open the record itself** — I have the title only. So this corroborates the York
catchment and supplies the programme name **Crosslinks**; it does not supply eligibility prose.

**Proposed change:** name **Crosslinks** as LOFT's York Region / South Simcoe residential programme
alongside B4's routing correction. **Confidence: MEDIUM** (title-level evidence only).
**Status: UNVERIFIED-AGAINST-ROW** — I did not print the carried `loc_loft_community_services` row.

---

## C4. ⛔ NO-DEFECT — `loc_community_living_central_york` catchment. **My correction was REFUTED by the carried row.**

I intended to file the MyCommunityHub description as a catchment correction:
> *"Our programs currently serve over **450 individuals** who reside in **Aurora, East Gwillimbury,
> Newmarket, Township of King, and Whitchurch Stouffville**."*

**The carried row already says exactly this, and says it better:**
> `serves_municipalities` = **`Newmarket|Aurora|East Gwillimbury|King|Whitchurch-Stouffville`**
> summary: *"…supports people with a developmental disability and their families **in the northern
> York towns — Newmarket, Aurora, East Gwillimbury, King and Whitchurch-Stouffville**…"*

**Identical five municipalities. No correction.** Recorded as a **no-defect confirmation** so the
verifier does not spend time on it, and as an independent corroboration of the carried row.

⚠ **One small live discrepancy, low confidence, flagged not filed:** the carried address is
*"575 Penrose Street, Newmarket, ON **L3Y 1A5**"*; MyCommunityHub's record gives *"575 Penrose St
Newmarket **L3Y 5L5**"*. Same street address, different postal code. **I would not act on the
MyCommunityHub value** — that platform's address data is demonstrably unreliable (its DramaWay record
carries the postal code `E6M2E3`, which is not an Ontario code at all). **Prefer the carried value
unless a first-party source says otherwise.**

---

## C5. ⛔ NO-DEFECT — `loc_community_living_york_south` catchment. **Also refuted by the carried row.**

MyCommunityHub description: *"Community Living York South (CLYS) is a non-profit organization that
supports people with **intellectual disabilities**… provides residential and community participation
supports to over **300 people**."*

**Carried row:** `serves_municipalities` = **`Markham|Richmond Hill|Vaughan`**; summary *"…in the
southern part of York Region — Markham, Richmond Hill, Vaughan and Thornhill — with supported
living, community participation, respite and family support."* Address, phone and charity number all
match what I found. **No correction.** Recorded as a no-defect confirmation.

---

## C6. `loc_kerrys_place` — DEPTH, and a caution rather than a defect

**Carried row:** `serves_municipalities` = `Toronto|Vaughan|Markham|Richmond Hill|Newmarket|Aurora|
King|East Gwillimbury|Georgina|Whitchurch-Stouffville`; summary *"It has a Toronto office and serves
families across the region."* Address carried as *"222 Lesmill Road, Toronto"*; MyCommunityHub
registers it at *"34 Berczy Street, **Aurora** L4G 1W9"* — **two real offices, not a conflict.**

**The caution:** Kerry's Place has **152 programmes on MyCommunityHub, 75 of them free, median $40**
— but **the named locations are overwhelmingly OUTSIDE York**: the programme titles say *"PA Day Camp
- **Peel**"*, *"FUNdamentals - **Guelph**"*, *"Let's Connect - **Mississauga**"*, *"Saturday Day
Respite Group - **Oshawa**"*, *"Creating Champions - **Milton**"*, *"Empower Her - **Brampton**"*.

**So the carried summary is not wrong** — it is correctly hedged (*"serves families across the
region"*). **But an answer must not turn that into "Kerry's Place runs programs near you"** for a
York family, because its bookable group programming largely is not in York.
**Proposed change: prose caution only, no field change. Confidence: HIGH** (read from the operator's
own API). **Status: VERIFIED-AGAINST-ROW.**

---

## C7. Not a correction — a NEW-ROW flag the row build should not miss

Three things I found have **zero presence in `data/`** and are therefore new rows, not corrections.
Recorded here only so they are not lost between files:

| Thing | grep over `data/` | Where the evidence is |
|---|---|---|
| **Community Homes for Opportunity (CHO)** | **zero hits** | extract record 19 |
| **CMHA York Region & South Simcoe** | **zero hits** for a York branch — `data/local_resources.csv` holds `loc_cmha_halton` only | extract record 19 |
| **Epilepsy — any service at all** | hits **only** in `data/diagnoses.csv` (Dravet, Tuberous Sclerosis). **Epilepsy is a zero-service diagnosis in Antonio today** | extract records 1–6 |
| **"Housing with Supports"** | **zero hits** — confirming finders 03 and 05 that the programme is uncarried | extract records 19–23 |
| **MyCommunityHub** | named in the `notes` of `loc_karis`, `loc_pegasus`, `loc_larche_toronto`, `loc_springboard`, and those notes record a **"MyCommunityHub provider scan 2026-06"** — **done for Toronto. Nobody had scanned it for York** | extract records 13–14 |
