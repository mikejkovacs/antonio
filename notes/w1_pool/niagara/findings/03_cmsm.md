# Niagara — modality `03_cmsm` — findings
**Service System Manager's own site, walked silo by silo. Model: Opus.**
Written early per the finder brief; re-saved throughout. Everything below was read 2026-08-21.

## ⚠ Read this before using anything here
`niagararegion.ca` serves **HTTP 200 with a 404 body** for every wrong path. Detector used
throughout this pass, established empirically at the top of the run:

| path | code | bytes | md5 | `<title>` |
|---|---|---|---|---|
| `/zzzz-definitely-not-a-page.aspx` | 200 | 9,913 | `7003258b711c0a9350d5dc76062e88d7` | **Page not Found - 404 Error** |
| `/qqqq-also-not-here.aspx` | 200 | 9,913 | `7003258b711c0a9350d5dc76062e88d7` | **Page not Found - 404 Error** |

Two unrelated wrong paths → **byte-identical bodies**. Any 9,913-byte / that-md5 response in this
pass is a 404. Every URL recorded LOADED-OK below was checked against that signature AND had its
body read. (A second false-200 md5, `16ebe1e71df0621f168c1b3a25738671`, also 9,913 B, appears for
wrong paths under `/main/` — same length, different hash, same meaning.)

---

# SILO 1 — Ontario Works / social-services discretionary layer

Regional landing: `https://www.niagararegion.ca/social-services/discretionary-benefits/default.aspx`
— LOADED-OK (200, 13,192 B, title "Discretionary Health Benefits"). It fans out to **five** child
pages, all LOADED-OK, all read in full:
`dental-and-dentures.aspx` · `funeral-services.aspx` · `health.aspx` · `housing.aspx` · `utilities.aspx`

Shared intake for the whole silo (verbatim, repeated across the child pages):
- Online: **https://owbenefits.niagararegion.ca** — "the Discretionary Benefits Portal"
- Phone **905-641-9960 ext. 6072** (health / housing / utilities)
- Fax **905-984-8760**
- Mail: **Ontario Works Discretionary Benefit Team, 234 Bunting Rd., St. Catharines, L2R 6Z4**
- "If you're receiving Ontario Works benefits, contact your casemanager directly."

⚠ **Discrepancy to resolve before publishing:** the discretionary pages give the fax as
**905-984-8760**; the Niagara Transit Benefit Pass page (read in Phase A, same team, same address)
gives **905-984-6759**. Both are first-party Niagara Region pages. Publish the phone, flag the fax.

⚠ **234 Bunting Rd. is the St. Catharines Community Service Office** (Phase A's office table) and
**905-641-9960 is its number** — the entire regional discretionary-benefit intake runs out of one
of the five counters, at the St. Catharines end of the region. West-end residents (Grimsby /
Lincoln / West Lincoln) are phoning a long-distance-adjacent exchange with no counter of their own.

### Discretionary Health Benefits (Niagara Region) — HIGH
- **What it is:** a regional fund that pays for health and safety items and services that neither
  OHIP nor ODSP/OW mandatory benefits cover — the single highest-value row in this modality.
- **Who runs it:** Niagara Region, Social Assistance and Employment Opportunities (regional / CMSM).
- **Which municipalities:** all twelve. "Niagara residents."
- **Catchment (source's words):** "Niagara residents receiving Ontario Works or Ontario Disability
  Support Program benefits."
- **Disability hook (verbatim eligibility):** ODSP receipt is one of the two qualifying statuses,
  and the item list is overwhelmingly disability equipment. Quoted list, complete, verbatim:
  > "AeroChambers · Air conditioners for severe asthma, chronic obstructive pulmonary disease or
  > emphysema · Beds due to a move · Blood pressure monitors · Breast pumps · Cleaning costs to
  > prevent eviction due to hoarding · Contact lenses for adults · CPAP supplies · Cribs ·
  > **Electric hospital beds for persons confined to a bed to prevent bedsores** · Electrical
  > muscle stimulation devices · Fridges · Glasses for adults · **Hearing aids** · **Home safety
  > items, such as grab bars, bath transfer benches, toilet and shower commodes** · Medical
  > marijuana vaporizer · **Orthotics** · **Pressure relief mattresses for persons confined to bed
  > to prevent bedsores** · **Prosthetic appliances** · Replacement of household items and personal
  > effects in emergency situations due to fire or flood · Stoves · **TENS machine** · Utility
  > disconnections"
- **⚠ THE ADP-FIRST RULE, verbatim** — this is the rule Phase A flagged and it is on the page:
  > "**The Assistive Devices Program must be used first for all eligible items. If you're receiving
  > Ontario Works, you may qualify to receive the remaining balance.** For more information,
  > contact the Assistive Devices Program at 1-800-268-6021."
  **Read that second sentence carefully.** The eligibility box says OW *or* ODSP; the ADP top-up
  sentence says only "**If you're receiving Ontario Works**". Taken literally the page promises the
  ADP co-payment top-up to OW recipients and is silent about ODSP recipients — who are exactly the
  people most likely to be buying an ADP-funded device. **I could not settle from the website
  whether an ODSP recipient gets the ADP balance covered.** Do not write "Niagara covers the ADP
  co-payment for ODSP recipients" from this page. One phone call to 905-641-9960 ext. 6072 settles
  it, and it should be asked in exactly those words.
- **Ages:** not stated; adult-framed items ("Contact lenses for adults", "Glasses for adults") but
  the list also carries cribs and breast pumps, so it is not age-gated as such.
- **Cost / value:** no global cap published for the health list. Sub-caps are published separately
  (dental $400/yr; housing stability $900 / $1,600 per 24 months; energy $2,000 per utility per 24
  months). **The Region publishes fee schedules for dental and dentures but not for the health list.**
- **⚠ How to apply — the operational rule that will otherwise cost a family the money, verbatim:**
  > "**Applications for financial assistance must be approved by Niagara Region before purchasing
  > an item or service.**"
  Needed: "One estimate outlining the cost for each item or service requested" and "Medical
  verification (letter) to support requests for medical necessities."
- **URLs:** parent `/social-services/discretionary-benefits/default.aspx` LOADED-OK ·
  child `/social-services/discretionary-benefits/health.aspx` LOADED-OK (200, 14,221 B, real body) ·
  portal `https://owbenefits.niagararegion.ca` (see hunt record)
- **Contact:** 905-641-9960 ext. 6072 · fax 905-984-8760 · 234 Bunting Rd., St. Catharines L2R 6Z4
- **Currency evidence:** the page carries a live winter service-disruption banner and links the
  current Discretionary Benefits Portal; the sibling utilities page carries a dated programme
  wind-down notice (below), i.e. the section is actively maintained.
- **Confidence: HIGH** for existence, eligibility, item list, application rule and contact.
  **MEDIUM-LOW on the ODSP/ADP top-up question specifically** — flagged, not smoothed.
- **Modality + provenance:** regional site, discretionary-benefits silo, walked from
  `/social-services/default.aspx`.
- **Already carried?** `grep -i 'Discretionary Health Benefit' data/programs.csv
  data/local_resources.csv` → 1 hit in `local_resources.csv` only, and it is **not** a Niagara row
  (no `Niagara Renovates`, `Niagara Regional Housing` or `Niagara Kids Benefit` anywhere in either
  file; the 15 Niagara-token rows in `local_resources.csv` are the shared HNHB/DSO/Passport bodies
  Phase A already reconciled). **NEW for this area.**

### Emergency Dental and Dentures (Niagara Region) — HIGH, and it carries a measured label trap
- **What it is:** two separate benefits — emergency dental treatment, and dentures — for adults on
  social assistance, plus a routing to Healthy Smiles Ontario for children.
- **⚠ THE TRAP — the two halves have DIFFERENT eligibility, and the disability half is the narrower
  one.** Verbatim:
  > Emergency dental services for adults: "You may be eligible for emergency dental services if
  > you're a Niagara resident who is: **Receiving Ontario Works, or a dependent adult on the
  > Ontario Disability Support Program**"
  > Denture services for adults: "**Niagara residents receiving Ontario Works or Ontario Disability
  > Support Program** may be eligible for denture services."
  So a **person receiving ODSP in their own right appears NOT to be eligible for the $400 emergency
  dental benefit** — only a *dependent adult* in an ODSP household is — while the **same person IS
  eligible for dentures**. That is a real, published, easily-missed asymmetry, and reading the page
  title ("Emergency Assistance") or the section heading would give the opposite answer. It is the
  brief's "read eligibility, never the label" trap in its purest form. Flagged as a question for
  the verifier rather than asserted: the likely explanation is that ODSP recipients get dental
  through their own provincial ODSP dental benefit and the Region backfills only their dependants,
  but **the page does not say that** and I did not find a page that does.
- **Cost / value:** "a maximum of **$400** emergency dental services per year as outlined in the
  Niagara Region emergency adult dental fee schedule." Dentures: "as outlined in the Niagara Region
  adult denture fee schedule." (Neither fee schedule is linked from the page — see hunt record.)
- **How to apply:** "you must make an appointment with the dentist or denturist of your choice."
  Provider-side eligibility is checked through **Accerta's Eligibility Verification Portal**;
  "**All denture services must first have a pre-determination form submitted and approved by
  Accerta.**" So the *provider*, not the family, drives the paperwork — worth telling a caregiver.
- **Children:** "Children and youth age 17 and under are eligible for assistance with dental
  services through **Healthy Smiles Ontario**… automatically enrol children in receipt of Ontario
  Works, Ontario Disability Support Program funds or **Temporary Care**." Provincial programme,
  1-844-296-6306 — routing knowledge, not a new row.
- **Contact:** **905-641-9960 ext. 6056** (a DIFFERENT extension from the rest of the silo's 6072).
- **URLs:** `/social-services/discretionary-benefits/dental-and-dentures.aspx` LOADED-OK
  (200, 11,686 B; note the `<title>` is "Emergency Assistance" — the title does not match the page).
- **Confidence: HIGH** on the published text; the ODSP-recipient dental exclusion is quoted, not
  inferred, but its *meaning* should be confirmed by phone before we answer on it.
- **Already carried?** No.

### Subsidized Funeral and Burial Services (Niagara Region) — HIGH
- **What it is:** the Region pays for a direct-disposition funeral, cremation or burial, at no cost
  to the applicant, and recovers the cost from the estate afterwards.
- **Eligibility, verbatim:** "Niagara residents receiving Ontario Works or Ontario Disability
  Support Program benefits" · "**Low income residents of Niagara may also be eligible**" — i.e. it
  is not gated on social assistance. Dependent child up to 17 is assessed on the parent/guardian.
- **⚠ The two rules that most often lose a family the money, verbatim:**
  > "**Requests for assistance after any payments have been made towards the funeral costs will be
  > denied.**"
  > "Applications for financial assistance must be approved by Niagara Region **before funeral
  > arrangements are finalized**."
- **What is covered:** direct disposition (no ceremony); cremation **through Bayview Crematorium in
  Burlington**, including transport there and back; purchase of a single burial or cremation plot;
  opening and closing costs. "Burial services must take place **within 60 days** of the funeral
  approval. **Niches, mausoleums and tombstones are not eligible items.**" Visitation, urn, clergy,
  notices etc. are the family's own cost.
- **Recovery:** "Niagara Region will recover all costs paid from the estate of the deceased,
  including any income or assets eligible for recovery, such as cash in bank accounts and **CPP
  Death Benefit**." Proof-of-death certificates are "marked 'not for financial gain' until the full
  costs of the services are recovered."
- **Out-of-scope test:** offsets exist for military service, MVA, workplace death, on-reserve First
  Nations members and victims of crime — checked first.
- **How to apply:** portal, or **905-641-9960 ext. 6026**. "you will be contacted **within one
  business day**." Weekend/holiday/religious-timing deaths: apply online or leave a message to be
  prioritised.
- **URL:** `/social-services/discretionary-benefits/funeral-services.aspx` LOADED-OK (200, 17,212 B).
- **Disability relevance:** ODSP-recipient eligibility is explicit; in scope on the
  income-with-a-disability-hook rule. A caregiver of a care receiver who dies is exactly the person
  who needs this and will not find it under a disability heading.
- **Confidence: HIGH.** **Already carried?** No.

### Discretionary Housing Stability Benefits (Niagara Region) — HIGH
- **What it is:** cash for rent arrears or last month's rent, to keep or secure housing.
- **Eligibility, verbatim:** "Niagara residents receiving Ontario Works or Ontario Disability
  Support Program benefits." Triggers listed include, verbatim: "Family violence · **Incapacity or
  death of a supporting caregiver or family member** · Overcrowding · Employment or training
  opportunities · A move to more affordable accommodations · Eviction · Uninhabitable premises where
  there is risk to health and safety · **Significant personal health issues** · **Discharge from
  institutions, such as correctional facilities, hospitals, long-term care homes, interval and
  transition homes**"
  Three of those triggers are disability/caregiving events in plain words — this is a caregiver-
  collapse and hospital-discharge benefit as much as a housing one.
- **Cost / value, verbatim:** "Individuals or couples are eligible for a maximum of **$900 once
  every 24 months**. Families with children are eligible for a maximum of **$1600 once every 24
  months**."
- **⚠ Deadlines, verbatim:** "**Approved before you pay** to secure or maintain housing" and
  "**Received no later than 30 days after your moving date.**"
- **URL:** `/social-services/discretionary-benefits/housing.aspx` LOADED-OK (200, 13,711 B).
- **Contact:** 905-641-9960 ext. 6072 · fax 905-984-8760 · 234 Bunting Rd., St. Catharines L2R 6Z4.
- **Confidence: HIGH. Already carried?** No.

### Utility Benefits — the assessed-for-everything bundle (Niagara Region) — HIGH
- **What it is:** a single assessment against four different utility-relief instruments. Verbatim:
  > "As part of the overall Utility Benefit program provided by Social Assistance and Employment
  > Opportunities, **individuals will be assessed for all utility relief benefits that they may
  > qualify for.**"
  That single sentence is the value of the row: a family applies once and is tested against LEAP,
  the Niagara Emergency Energy Fund, OW/ODSP Discretionary Benefits and OESP together.
- **The four instruments, as the Region states them:**
  1. **Low-Income Energy Assistance Program (LEAP)** — provincial. "up to **$650** in emergency
     assistance for electricity bills (**$780** if your home is heated electrically)" and "**$500**
     for natural gas bills."
  2. **⭐ Niagara Emergency Energy Fund** — **local and the one we do not carry as a Niagara row.**
     Verbatim: "helps with energy related emergencies… assistance with payment of utility arrears
     to prevent disconnection for electricity or natural gas **up to a maximum of $2000 per utility
     once every 24 months**."
  3. **OW/ODSP Discretionary Benefits** — "provided… in collaboration with the Niagara Emergency
     Energy Fund, Low-Income Energy Assistance Fund and the Ontario Electricity Support Program.
     **Discretionary Benefits may also help with water disconnection costs.**" (Water is outside
     LEAP entirely — a real gap this fills.)
  4. **Ontario Electricity Support Program (OESP)** — provincial monthly bill reduction.
- **Eligibility, verbatim:** "a Niagara resident who is receiving: Ontario Works · Ontario
  Disability Support Program benefits · **Low-income**" — the third bullet means the fund is not
  restricted to social assistance.
- **Documents:** "A current bill **and disconnection notice** in your name" + arrears confirmation;
  non-OW/ODSP applicants additionally need ID and income verification for every household member 18+.
- **URL:** `/social-services/discretionary-benefits/utilities.aspx` LOADED-OK (200, 16,680 B).
- **Contact:** portal, or **905-641-9960 ext. 6072**.
- **Confidence: HIGH. Already carried?** `grep -i 'Emergency Energy'` → 1 hit in `programs.csv`,
  which is the **provincial** LEAP-family row, not Niagara's own $2,000 fund. **NEW.**

### ⭐ SETTLES A PHASE-A OPEN QUESTION — the Niagara Kids Benefit end date
Phase A open item #6 was: *"The Niagara Kids Benefit (ex-ProKids) end date. The Region's page 404s;
no first-party dated wind-down notice. 'No regional recreation subsidy' is MEDIUM confidence."*

**Found it.** It is a banner on the **Utility Benefits** page — a page nobody would search for a
recreation subsidy on. Verbatim, first-party, on `niagararegion.ca`:
> "**The Niagara Kids Benefit ends Dec. 31, 2023.**"

That is the dated first-party artifact. **Niagara Region operates no region-wide recreation fee
subsidy; the Kids Benefit ended 2023-12-31.** Phase A's MEDIUM can be raised to HIGH. (It is also a
neat instance of the brief's "what good looks like": the fact was on the wrong page's banner.)
