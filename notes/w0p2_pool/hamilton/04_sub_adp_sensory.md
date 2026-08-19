# Hamilton retro-sweep — FINDER 04 SUB-AGENT A
## ADP · Home Oxygen · Ontario Health atHome HNHB · School Health Professional Services · Vision/Hearing/Deaf bodies

STATUS: IN PROGRESS (re-saved as work proceeds). Started 2026-08-19.

Assigned items:
1. ADP authorizers + vendors serving Hamilton, by device category
2. Home Oxygen Program (ADP route) in Hamilton + respiratory/ventilator equipment
3. Ontario Health atHome HNHB — Hamilton office address + phone; school stream; paeds stream
4. School Health Professional Services / school-based OT/PT/SLP in HWDSB + HWCDSB
5. CNIB Hamilton · Canadian Hearing Services Hamilton · Hamilton Deaf-serving orgs

---

# HEADLINE METHOD WIN

The Ontario open-data catalogue (data.ontario.ca CKAN API) publishes **the ADP vendor/authorizer registries as machine-readable CSVs, refreshed March 2026**. This is the authoritative, dated, downloadable answer to "who is the ADP delivery agent in Hamilton" — no search needed. Eight datasets, all `metadata_modified 2026-03-25`, files named `*_march_2026.csv`:

| dataset id | resource file | rows (ON) | Hamilton-area rows |
|---|---|---|---|
| `mobility-aid-vendors` | `mobility_devices_vendors_en_march_2026.csv` | 1173 | 53 |
| `hearing-device-vendors` | `hearing_aids_vendors_en_march_2026.csv` | 1145 | 45 |
| `hearing-device-vendors` | `hearing_implants_vendors_en_march_2026.csv` | 79 | **0** |
| `hearing-device-vendors` | `telecommunication_device_vendors_en_march_2026.csv` | 33 | 2 |
| `respiratory-equipment-and-supplies-vendors` | `respiratory_devices_vendors_en_march_2026.csv` | 1769 | 49 |
| `home-oxygen-therapy-vendors` | `home_oxygen_vendors_en_march_2026.csv` | 155 | 5 |
| `communication-aid-vendors` | `communication_aids_vendors_en_march_2026.csv` | 88 | 2 |
| `visual-aid-services` | `visual_aids_vendors_en_march_2026.csv` | 198 | 5 |
| (also present, not my scope) | `garments-pumps-and-braces`, `prosthetic-limbs`, `facial-prosthetics` | — | — |

Schema for every file: `Vendor, Device, Address, City, Postal Code, Telephone, E-mail`.
API pattern (all LOADED-OK, HTTP 200):
- `https://data.ontario.ca/api/3/action/package_search?q=assistive+devices&rows=20` → 12 datasets
- `https://data.ontario.ca/api/3/action/package_show?id=<dataset-id>` → resource download URLs

Hamilton filter used: City ∈ {Hamilton, Dundas, Ancaster, Stoney Creek, Flamborough, Glanbrook, Waterdown, Binbrook, Mount Hope, Carlisle, Freelton, Lynden, Copetown, Greensville, Troy, Hannon} — i.e. post-2001-amalgamation City of Hamilton.

**Standing-source recommendation:** these 12 datasets should become standing `layer1-refresh` sources — they are versioned by month in the filename, so drift is detectable by re-running `package_show`.

---

# FINDINGS

## ITEM 1 — ADP: AUTHORIZERS AND VENDORS SERVING HAMILTON

### ADP — Assistive Devices Program (the provincial programme itself)
- **What it is:** Ontario Ministry of Health programme that pays a share of the cost of personalised assistive equipment for people with long-term physical disabilities.
- **Who runs it:** Ministry of Health, ADP branch — **centrally administered**, 7th Floor, 5700 Yonge Street, Toronto ON M2M 4K5; email `assistivedevicesprogram@opddp.ca`; fax 416-327-8192. **There is NO Hamilton ADP office.** The local layer is entirely (a) registered *authorizers* (clinicians/clinics who assess and sign the application) and (b) registered *vendors* (businesses that sell and submit).
- **Catchment:** Ontario-wide. Source's words (every device page): "To qualify, you must: be an Ontario resident, have a valid Ontario health card."
- **Disability hook:** QUOTED from `/page/enteral-feeding-and-ostomy`: "have a physical disability requiring enteral feeding to maintain nutrition". From `/page/ventilator-equipment-and-supplies`: "have a disability requiring a ventilator and/or related equipment for 6 months or longer". From `/page/home-oxygen-therapy`: "meet medical eligibility criteria (hypoxemia at rest, for example) for oxygen therapy". Income is explicitly NOT a factor — "We do not consider your income." (repeated on every device page).
- **Ages:** all ages; several device streams have age modifiers (oxygen saturation monitors "for individuals aged 18 or younger only"; 100% oxygen coverage "if you are 65 or older").
- **URLs:** parent `https://www.ontario.ca/page/assistive-devices-program` — LOADED-OK (200). Children all LOADED-OK (200): `/page/mobility-aids`, `/page/hearing-devices`, `/page/visual-aids`, `/page/communication-aids`, `/page/respiratory-equipment-and-supplies`, `/page/ventilator-equipment-and-supplies`, `/page/home-oxygen-therapy`, `/page/enteral-feeding-and-ostomy`, `/page/get-support-for-diabetes-equipment-and-supplies`, `/page/garments-pumps-and-braces`, `/page/breast-prostheses-and-artificial-limbs`, `/page/artificial-eyes-and-facial-prosthetics`.
  - **404s worth recording** (guessed slugs, all wrong — the real slugs are the ones above): `/page/insulin-pumps-and-supplies` 404, `/page/ostomy-supplies` 404, `/page/enteral-feeding-pumps-and-supplies` 404, `/page/diabetes-supplies` 404.
- **Currency evidence:** `/page/ventilator-equipment-and-supplies` footer "Updated: February 18, 2026 / Published: June 27, 2025". `/page/home-oxygen-therapy` footer "Updated: July 10, 2025 / Published: December 07, 2016". Vendor registries all March 2026.
- **New?** ADP itself is already in Layer 1 (`prog_adp`). **The Hamilton local delivery layer below is NEW.**

---

### Hamilton Health Sciences Corp — Ron Joyce Children's Health Centre (ADP AAC clinic + seating clinic + hearing + TTY)
**This is the single most valuable find of Item 1.** RJCHC is the ADP-registered site in Hamilton for FOUR device categories at once.

- **What it is:** the ADP-registered clinic/authorizer site for communication aids (AAC), seating, hearing aids, and telecommunication devices in Hamilton.
- **Who runs it:** Hamilton Health Sciences Corporation (registry vendor name: "Hamilton Health Sciences Corp"), at Ron Joyce Children's Health Centre.
- **Address:** **237 Barton St E, Ron Joyce Children's Health Centre, Hamilton ON L8L 2X2**
- **Phone:** **905-521-2100**
- **Registry emails (as published):** `haardeng@HHSC.CA; hockleyr@HHSC.CA; P&O-ProstheticsEstimates@HHSC.CA; deanch@hhsc.ca`
- **ADP categories it holds, with the registry's own Device labels:**
  - `Communication Aids (Clinics)` — **this is the named Hamilton AAC clinic the brief asked for**
  - `Communication Aids (Individual Authorizers)` — i.e. HHS also holds individual authorizer registrations, not just a clinic registration
  - `Seating` (mobility file) — **this is the named Hamilton hospital-based seating clinic the brief asked for**. NB: HHS appears under `Seating` ONLY — not under Ambulation Aids, Manual Wheelchairs or Power Wheelchairs. Those are commercial vendors.
  - `Hearing Aids` (listed as "237 Barton St E., c/o RJCHC")
  - `Telecommunication Device` (TTY)
- **Catchment:** the registry publishes no catchment field — it is a province-wide list of registered sites, located by address. Catchment is therefore INFERRED-BY-LOCATION, not stated. Flag for the critic.
- **Disability hook:** NO-ELIGIBILITY-PROSE in the registry itself. The hook lives on the ADP device pages (quoted above) — the vendor list is a directory, not an eligibility document.
- **Ages:** RJCHC is a paediatric site (Hamilton Health Sciences / McMaster Children's Hospital); the registry does not state an age limit. NEEDS-BROWSER to confirm whether the AAC clinic serves adults.
- **URLs:** the two registry CSVs above, both LOADED-OK (HTTP 200, 22,326 and 240,207 bytes).
- **Currency evidence:** file `communication_aids_vendors_en_march_2026.csv`, resource `last_modified 2026-03-25T15:55:09`.
- **Confidence:** HIGH on identity/address/phone/categories (primary ministry registry, dated 3 months old). MEDIUM on catchment + ages (registry is silent).
- **New?** YES — no Hamilton ADP clinic/authorizer is in Layer 1.

### St. Joseph's Healthcare Hearing Aid Clinic (ADP hearing authorizer, Hamilton, hospital-based)
- **What it is:** hospital audiology department registered with ADP for hearing aids.
- **Who runs it:** St. Joseph's Healthcare Hamilton.
- **Address:** **50 Charlton Ave E., Audiology Dept, Level O, Rm D03, Hamilton ON L8N 4A6**
- **Phone:** **905-521-6101**
- **Device:** `Hearing Aids`
- **Disability hook:** NO-ELIGIBILITY-PROSE in the registry. ADP hearing page carries it.
- **URL:** `hearing_aids_vendors_en_march_2026.csv` — LOADED-OK.
- **Currency evidence:** resource `last_modified 2026-03-25T15:42:13`.
- **Confidence:** HIGH. **New?** YES.

### ADP hearing-aid vendors, City of Hamilton — full enumeration (45 registry rows → 45 distinct sites)
From `hearing_aids_vendors_en_march_2026.csv`. This IS an enumeration (whole-file filter, not a capped keyword search).

| Vendor | Address | City | Postal | Phone |
|---|---|---|---|---|
| **Canadian Hearing Services** | unit 119, 50 Dunburn St S | Hamilton | L8P 4W3 | 905-522-0755 |
| **St. Joseph's Healthcare Hearing Aid Clinic** | 50 Charlton E., Audiology Dept, Level O, Rm D03 | Hamilton | L8N 4A6 | 905-521-6101 |
| **Hamilton Health Sciences Corp** | 237 Barton St E., c/o RJCHC | Hamilton | L8L 2X2 | 905-521-2100 |
| Connect Hearing | unit 205, 132 Parkdale Ave S | Hamilton | L8K 3P3 | 905-312-4703 |
| Connect Hearing | unit 208, 180 James St. S. | Hamilton | L8P 4V1 | 905-523-7983 |
| Connect Hearing | unit 8, 1300 Garth St. | Hamilton | L9C 4L7 | 905-574-5358 |
| Connect Hearing | unit 203, 980 Queenston Rd. | Stoney Creek | L8G 1B9 | 905-664-3033 |
| Connect Hearing | unit 308, 15 Mountain Ave. S. | Stoney Creek | L8G 2V6 | 905-664-5310 |
| Costco Wholesale Canada Ltd. | 100 Legend Court | Ancaster | L9K 1J3 | 905-304-2470 |
| Costco Wholesale Canada Ltd. | 1330 South Service Rd | Stoney Creek | L8E 5T4 | 289-335-4840 |
| Essential Hearing Services Inc. | 120 Wilson St W | Ancaster | L9G 1N3 | 905-648-1990 |
| G. Gall Hearing and Tinnitus Centre | unit 201, 180 James St S | Hamilton | L8P 4V1 | 905-527-8858 |
| Hamilton Hearing Clinic | 3 - 920 Upper Wentworth St. | Hamilton | L9A 5C5 | 905-385-8383 |
| Healthy Hearing Centre Inc. | 40 King St E | Dundas | L9H 1B8 | 289-238-8649 |
| Hear Right Canada | unit 258, 2 King St W | Hamilton | L8P 1A1 | 289-246-9366 |
| Hear Right Canada Queenston | unit 105, 280 Queenston Rd. | Hamilton | L8K 1H1 | 289-389-9599 |
| Hear Right Canada Upper James | unit B22, 651 Upper James St. | Hamilton | L9C 5R8 | 905-667-8866 |
| Hear Right Canada Waterdown | unit 101, 105 Clappison Ave. | Waterdown | L8B 0Y2 | 905-689-5554 |
| HearCANADA | unit 106, 849 Upper Wentworth St | Hamilton | L9A 5H4 | 905-389-9919 |
| HearCANADA | unit 8-9, 94 Main St. | Hamilton | L9H 2R1 | 905-627-3203 |
| Hearing Instrument Services | 1284 Barton St E | Hamilton | L8H 2W1 | 905-549-2481 |
| Hearing Solutions | unit 0277A, 999 Upper Wentworth St | Hamilton | L9A 4X5 | 289-780-4512 |
| Hearing Solutions | unit C12A, 75 Centennial Parkway N | Hamilton | L8E 2P2 | 905-560-8585 |
| HearingLife | unit 1, 160 Centennial Pkwy N | Hamilton | L8E 1H9 | 905-662-8275 |
| HearingLife | unit 1A, 880 Upper Wentworth St | Hamilton | L9A 5H2 | 905-574-9196 |
| HearingLife | unit 402, 25 Charlton Ave E | Hamilton | L8N 1Y2 | 905-529-6251 |
| HearingLife | unit 8, 841 Upper Wentworth St | Hamilton | L9A 4W5 | 905-547-3327 |
| HearingLife | unit 15, 67 Wilson St W | Ancaster | L9G 1N1 | 905-901-1226 |
| HearingLife | unit 8A, 119 Osler Dr, University Plaza 1 | Dundas | L9H 6X4 | 905-628-1498 |
| Hometown Hearing Centre | unit M-6, 414 Victoria Ave N | Hamilton | L8L 5G8 | 905-662-3483 |
| Hometown Hearing Centre | 255 Dundas St E | Waterdown | L8B 0E5 | 519-220-1919 |
| Hometown Hearing Centre | unit 1A, 35 Upper Centennial Pkwy | Stoney Creek | L8K 3W2 | 905-769-0876 |
| Life Hearing Solutions | unit 11, 640 Mohawk Rd W | Hamilton | L9C 1X6 | 289-755-0295 |
| Loud & Clear Hearing Healthcare | 35 Upper Centennial Pkwy | Stoney Creek | L8J 3W2 | 905-662-3130 |
| Open Door Hearing Co. | 165 Locke St S | Hamilton | L8P 4B2 | 705-817-1870 |
| Sense of Hearing | unit 102, 68 Centennial Pkwy S | Hamilton | L8G 2C5 | 905-662-3130 |
| Sense of Hearing | 9 - 245 Dundas St. E. | Waterdown | L8B 0E9 | 905-339-1397 |
| Serenity Hearing | unit 16b, 550 Fennell Ave E | Hamilton | L8V 4S9 | 905-574-4187 |
| Serenity Hearing | unit 500A, 723 Rymal Rd W | Hamilton | L9B 2W1 | 905-383-4971 |
| Serenity Hearing | unit 3, 168 Barton St | Stoney Creek | L8E 2K3 | 905-664-3339 |
| Serenity Hearing | unit D203, 1144 Wilson St W | Ancaster | L9G 3K9 | 905-304-4328 |
| Sound Choice | unit 219, 1104 Fennel Ave E | Hamilton | L8T 1R9 | 905-393-5553 |
| Total Hearing Centre | unit 1, 352 Wilson St E | Ancaster | L9G 2C2 | 905-304-7825 |
| Total Vision and Hearing | unit 2, 803 Golf Links Rd | Ancaster | L9K 1L5 | 905-648-2208 |
| Whisper Audiology | unit 2, 621 Barton St | Stoney Creek | L8E 5M1 | 905-921-8413 |

**Layer 1 implication:** do NOT row-build 45 retail audiology franchises. The rows that matter are the three non-commercial/hospital ones (CHS, St. Joseph's, HHS-RJCHC) plus a routing fact: "ADP hearing-aid vendors are numerous in Hamilton; the ministry publishes the live list at data.ontario.ca / ontario.ca `/page/hearing-devices`."

### VERIFIED ABSENCE — cochlear-implant replacement speech processors
`hearing_implants_vendors_en_march_2026.csv` — 79 rows province-wide, **0 in the City of Hamilton** (whole-file scan, not a keyword search; method = downloaded the full CSV and filtered the City column). So a Hamilton family needing a replacement cochlear-implant speech processor must go outside Hamilton. **Recorded as a real finding, not a failure.** NEEDS-BROWSER only if we want to name which city they are routed to.

### ADP visual-aid authorizers/vendors, Hamilton — full enumeration (5 rows)
| Vendor | Device | Address | City | Postal | Phone |
|---|---|---|---|---|---|
| HT Consulting | Visual Aids (High-Tech) | 1227 Main St E | Hamilton | L8K 1A5 | 905-544-7551 |
| HT Consulting | Visual Aids (Low-Tech) | 1227 Main St E | Hamilton | L8K 1A5 | 905-544-7551 |
| Dr. Roth, Paul I. | Visual Aids (Low-Tech) | 164 1/2 King St E | Hamilton | L8N 1B2 | 905-527-5277 |
| Mountain Eye Care | Visual Aids (Low-Tech) | 535 Upper Wellington St | Hamilton | L9A 3P7 | 905-389-4201 |
| Dr. De Rubeis, George | Visual Aids (Low-Tech) | 20 King St W | Stoney Creek | L8G 1G8 | 905-662-1375 |

**Finding of note:** **CNIB does NOT appear anywhere in the ADP visual-aids registry** — not in Hamilton and not anywhere in Ontario (regex scan of all 8 downloaded files for `CNIB` returned zero rows). So the ADP visual-aid route in Hamilton runs through HT Consulting and three optometry practices, NOT through CNIB. This is a correctable misconception worth carrying in Layer 1.
**HT Consulting is the only Hamilton vendor registered for High-Tech visual aids** (CCTV/computer-based reading and writing systems) — that is the single most operationally useful row in this table.

### ADP mobility vendors, Hamilton — full enumeration (16 distinct sites)
Device labels: `Ambulation Aids`, `Seating`, `Wheelchairs (Manual)`, `Wheelchairs (Power)`.

| Vendor | Address | City | Postal | Phone | Categories |
|---|---|---|---|---|---|
| **Hamilton Health Sciences Corp (RJCHC)** | 237 Barton St E | Hamilton | L8L 2X2 | 905-521-2100 | **Seating ONLY** |
| Motion Hamilton | unit 3, 211 Pritchard Rd | Hamilton | L8W 0B4 | 800-520-4838 | Ambulation, Seating, WC Manual, WC Power |
| AGTA Home Health Care Hamilton–Niagara | unit 2, 646 Parkdale S | Hamilton | L8H 5Z1 | 905-516-0305 | all 4 |
| C & Dc Orthopaedic Services | 280 Barton St E | Hamilton | L8L 2X3 | 905-529-0395 | all 4 |
| Essential Home Care Products Inc. | unit 4, 40 Centennial Pkwy N | Hamilton | L8E 1H6 | 905-549-4800 | all 4 |
| First Place Pharmacy | 117 - 350 King St E. | Hamilton | L8N 3Y3 | 905-540-8877 | all 4 |
| Independent Abilities Group Inc. | 670 Concession | Hamilton | L8V 4T9 | 289-396-7971 | all 4 |
| Lee's Dundas Pharmacy | 58 King St East | Dundas | L9H 1B8 | 905-627-4584 | all 4 |
| Limeridge Medical Pharmacy | unit 100, 849 Upper Wentworth St | Hamilton | L9A 5H4 | 905-574-5333 | all 4 |
| Main Street Health Recovery | unit 1, 150 Main Street W | Hamilton | L8P 1H8 | 905-524-3709 | all 4 |
| Rexall Pharmacy | 1119 Fennell Ave E | Hamilton | L8T 1S2 | 905-385-7002 | all 4 |
| Shoppers Drug Mart #1056 | 133 King St. W. | Dundas | L9H 1V3 | 905-628-0404 | all 4 |
| Wellwise by Shoppers Drug Mart | 1575 Upper Ottawa | Hamilton | L8W 3E2 | 905-560-5661 | all 4 |
| Marchese Pharmacy | 316 James St. N. | Hamilton | L8L 1H2 | 905-528-4201 | Ambulation only |
| Prisms Pharmasave Pharmacy | 155 James St S | Hamilton | L8P 3A4 | 905-527-5771 | Ambulation only |
| Queen Lake Pharmacy | 10 - 910 Queenston Rd. | Stoney Creek | L8G 1B5 | 905-662-0096 | Ambulation only |
| Stoney Creek Medical Pharmacy | unit 101, 980 Queenston Rd | Stoney Creek | L8G 1B9 | 905-664-3311 | Ambulation only |

**Operational point worth a Layer 1 row:** ADP mobility aids require an OT/PT authorizer, not just a vendor. Source's words (`mobility-aid-vendors` dataset notes): *"Find a business registered with the Assistive Devices Program (ADP) to sell you a mobility aid. Your occupational therapist or physiotherapist can help you."* The registry lists **vendors only** — the mobility *authorizer* registry is NOT published as open data. That authorizer is usually reached through Ontario Health atHome, the RJCHC seating clinic, or a hospital OT. **This is a genuine gap in the public data and a real navigation trap for families.**

### ADP diabetic equipment / insulin pumps — Hamilton route
- **Route:** NOT a vendor registry. Source's words (`/page/get-support-for-diabetes-equipment-and-supplies`): *"Get examined by members of a Diabetes Education Program (DEP) registered with the ADP."*
- **Hamilton DEPs (from `diabetes-education-program` dataset, adults file):**
  - **The Boris Clinic — Diabetes Care & Research Program (4Z)**, 1200 Main Street West, Hamilton L8N 3Z5, **905-521-2100** (Hamilton Health Sciences / McMaster site)
  - **Pediatric Diabetes Clinic 2G**, 1200 Main Street West, Hamilton L8N 3Z5, **905-521-2100** (McMaster Children's Hospital — this is the paediatric route, and it is listed in the ADULTS file, which is a data quirk)
  - **St. Joseph's Health Care Hamilton**, 100 West 5th Street, Hamilton L8N 3K7, **905-522-1155**
- **Disability hook:** QUOTED — *"If you have type 1 diabetes and meet the specific medical eligibility criteria, we will help cover the cost of insulin pumps and supplies used with them."* Income-blind: *"We do not consider your income."*
- **Value:** *"100% of the ADP price of an insulin pump"*; *"up to a maximum of $2,400 a year for supplies used with an insulin pump, paid to you in $600 installments every 3 months"*; *"full coverage for a real-time glucose monitoring system"*.
- **URLs:** `https://www.ontario.ca/page/get-support-for-diabetes-equipment-and-supplies` LOADED-OK; dataset `https://data.ontario.ca/api/3/action/package_show?id=diabetes-education-program` LOADED-OK; adults CSV `moh-diabetes-education-programs-adults-en-utf8-2022-05-18.csv` LOADED-OK.
- **⚠ CURRENCY CAVEAT:** the DEP dataset's `metadata_modified` is **2023-10-20** and the resource files are dated **2022-05-18 / 2022-04-28** — nearly four years stale, unlike the March-2026 vendor files. The **children's** DEP file has **19 rows province-wide and NO Hamilton entry** at all, while a paediatric clinic appears in the adults file. Treat the DEP addresses as MEDIUM confidence. **NEEDS-BROWSER: confirm the Boris Clinic and Pediatric Diabetes Clinic 2G are current.**
- **Confidence:** HIGH on the mechanism (DEP is the gate, not a vendor), MEDIUM on the specific clinic rows.
- **New?** YES.

### ADP ostomy supplies — Hamilton route
- **ANSWER: administered centrally, no local agent.** There is no ostomy vendor registry and no local authorizer. Source's words: *"See your doctor or a nurse practitioner for an exa[mination]"* then submit to ADP by email/fax/mail (Toronto address above). Money is paid **to the person**, not a vendor.
- **Disability hook:** QUOTED — must have *"one of the following types of permanent ostomies: colostomy, ileostomy, fecal continent reservoir, urostomy, ileal conduit, urinary continent reservoir"* or *"a temporary ostomy that is required for 6 months or longer"*.
- **Value:** *"$975 per ostomy each year… paid to you in 2 instalments (every 6 months)"*; **$1,300** per ostomy per year if in a long-term care home or on **OW / ODSP / ACSD**. ← the ODSP/ACSD uplift is a cross-programme interaction worth a Layer 1 `program_interactions` row.
- **URL:** `https://www.ontario.ca/page/enteral-feeding-and-ostomy` LOADED-OK.
- **New?** YES.

### ADP enteral feeding pumps — Hamilton route
- **ANSWER: administered centrally, no registered vendor list.** Source's words: *"You choose where to buy the supplies. Your doctor, the nurse practitioner or nutritional specialist can help you find a retailer near you."* Application goes to the Toronto ADP office by email/fax/mail.
- **Disability hook:** QUOTED — *"have a physical disability requiring enteral feeding to maintain nutrition; need pump-feedings for 6 hours or more per day; not be a resident of a long-term care home"*.
- **Value:** *"up to $549.75 for a portable pump, or $355.50 for a stationary pump"* + *"$1,500 per year (paid in 4 installments)"* for supplies — rising to **$733 / $474** and **$2,000/yr** on **OW / ODSP / ACSD**. Another interaction row.
- **URL:** `https://www.ontario.ca/page/enteral-feeding-and-ostomy` LOADED-OK.
- **New?** YES.

---

## ITEM 2 — HOME OXYGEN + RESPIRATORY/VENTILATOR IN HAMILTON

### ADP Home Oxygen Program — Hamilton registered vendors (complete, 5 of 155 province-wide)
| Vendor | Address | City | Postal | Phone |
|---|---|---|---|---|
| **St. Joseph's ProResp Inc.** | 111 - 34 Stonechurch Rd. | Hamilton | L9K 1S5 | 905-529-2166 |
| **ProResp Inc.** | unit 111, 34 Stone Church Rd W | Hamilton | L9K 1S5 | 905-529-2166 |
| Canadian Home Healthcare Inc. | 411 Charlton Ave W | Hamilton | L8P 2E6 | 905-540-1678 |
| Medigas | unit 4, 55 Frid St | Hamilton | L8P 4M3 | 905-312-0991 |
| Vitalaire | unit 21, 1405 Upper Ottawa St | Hamilton | L8W 1N3 | 905-387-0082 |

NB the registry carries **both** "ProResp Inc." and "St. Joseph's ProResp Inc." at the *same address and same phone* (34 Stone Church Rd W, unit 111, 905-529-2166) — a joint venture between St. Joseph's Healthcare Hamilton and ProResp. St. Joseph's ProResp additionally holds a hospital-campus site at **2 - 50 Charlton Ave E., 4th Floor, Hamilton L8N 4A6** (respiratory file only, not oxygen).

- **How a family is referred (source's words, `/page/home-oxygen-therapy`):** five steps — (1) *"See your doctor or nurse practitioner who will conduct the necessary tests"*, (2) *"Get the application form filled out by your doctor or nurse practitioner"*, (3) *"Choose a business registered with the ADP to provide you with home oxygen therapy"*, (4) *"Meet with the business. They will fill out their part of the form"*, (5) *"The business will electronically submit the completed form to the ADP on your behalf."* **There is no local ADP office in the loop — the vendor is the local agent.**
- **Cost / value:** *"we cover 75% of the cost of home oxygen therapy. You pay 25% of the cost."* **100%** coverage if 65+, in a long-term care home, on **OW / ODSP / ACSD**, or *"you receive professional services (such as physiotherapy in your home) through Ontario Health atHome."* ← **that last clause is a high-value, easy-to-miss interaction: being on OH atHome home therapy flips home oxygen from 75% to 100% coverage.** Strong candidate for a `program_interactions` row.
- **Renewal:** *"Your home oxygen therapy must be renewed every year. The business providing you with home oxygen therapy will contact you."*
- **Currency evidence:** page footer "Updated: July 10, 2025"; vendor file `last_modified 2026-03-25T15:45:30`.
- **Confidence:** HIGH. **New?** YES.

### ADP respiratory equipment — Hamilton registered vendors (complete, 10 distinct sites)
Device labels: `Airway Clearance Devices`, `Apnea/Cardiorespiratory Monitors`, `Compressors`, `Positive Airway Pressure Systems`, `Suction Devices`.

| Vendor | Address | City | Postal | Phone | Categories |
|---|---|---|---|---|---|
| St. Joseph's ProResp Inc. | 2 - 50 Charlton Ave E., 4th Floor | Hamilton | L8N 4A6 | 905-529-2166 | all 5 |
| St. Joseph's ProResp Inc. | 111 - 34 Stonechurch Rd. | Hamilton | L9K 1S5 | 905-529-2166 | all 5 |
| ProResp Inc. | 111 - 34 Stone Church Rd. W. | Hamilton | L9K 1S5 | 905-529-2166 | all 5 |
| Canadian Home Healthcare Inc. | 411 Charlton Ave | Hamilton | L8P 2E6 | 905-540-1678 | all 5 |
| Complete Respiratory Care | unit 5, 726 Upper Gage Ave | Hamilton | L8V 4K1 | 905-527-2727 | all 5 |
| Medigas | 55 Frid St., #4 | Hamilton | L8P 4M3 | 905-312-0991 | all 5 |
| Vitalaire | unit 21, 1405 Upper Ottawa St | Hamilton | L8W 1N3 | 905-387-0082 | all 5 |
| Wellwise by Shoppers Drug Mart | 1575 Upper Ottawa | Hamilton | L8W 3E2 | 905-560-5661 | all 5 |
| SleepNet Inc. | unit 4, 35 Main St N | Waterdown | L8B 1R4 | 905-689-0909 | all 5 |
| CPAP Central Inc. | unit 5A, 754 Queenston Rd | Hamilton | L8G 1A4 | 289-389-1730 | Apnea monitors, Compressors, PAP |
| Home Sleep Care | unit M11, 414 Victoria Avenue North | Hamilton | L8L 5G8 | 519-755-4545 | PAP only |

- **Currency evidence:** `respiratory_devices_vendors_en_march_2026.csv`, resource `last_modified 2026-03-25T15:53:46`.
- **Confidence:** HIGH. **New?** YES.

### Ventilator equipment — ADP Ventilator Equipment Pool
- **ANSWER: administered centrally, no local agent, and it is NOT a vendor purchase — it is a free loan.**
- Source's words: *"the Assistive Devices Program's (ADP) Ventilator Equipment Pool can loan you new or recycled life support equipment at no cost… All equipment provided by the Ventilator Equipment Pool is loaned to you free of charge."* Covers *"home ventilators; bi-level positive airway pressure systems with backup rates; mechanical in-exsufflation devices (for example, cough assist devices); oxygen saturation monitors (for individuals aged 18 or younger only)."*
- **Disability hook:** QUOTED — *"have a disability requiring a ventilator and/or related equipment for 6 months or longer"*. Excluded if *"you reside in a long-term care home or are an inpatient of an acute or chronic care hospital."*
- **Supplies grant:** *"$420 per year ($105 every 3 months)"*, rising to *"$560 per year ($140 every 3 months)"* on **OW / ODSP / ACSD**. Renew every 2 years.
- **How a family gets in:** *"You must be examined by a doctor… Your doctor will then submit your application forms to the ADP's Ventilator Equipment Pool for processing."* Physician-gated; no self-referral, no local office.
- **URL:** `https://www.ontario.ca/page/ventilator-equipment-and-supplies` LOADED-OK. Footer "Updated: February 18, 2026".
- **⚠ UNSETTLED:** the VEP's own operating address is not on the ontario.ca page. NEEDS-BROWSER / follow-up.
- **Distinction worth carrying:** cough-assist and backup-rate BiPAP come **free on loan from VEP**, while plain CPAP/BiPAP comes from a **local respiratory vendor** under the respiratory stream. Families and even clinicians conflate these. **This is a genuinely high-value Layer 1 distinction.**
- **New?** YES.

---

## ⚠ ADDRESS CONFLICT — RJCHC (resolve before row-building)
The **ADP vendor registry** gives Hamilton Health Sciences' ADP-registered address as **"237 Barton St E, Ron Joyce Children's Health Centre, Hamilton L8L 2X2"**. **HHS's own website gives RJCHC's address as "325 Wellington St N, Hamilton ON L8L 0A4"** on every RJCHC clinic page (Technology Access Clinic, School Based Rehabilitation Services, CDRP, Audiology, Adult Complex Wheelchair and Seating Clinic — five independent pages, all agreeing).
**237 Barton St E is Hamilton General Hospital's address, not RJCHC's.** The ADP registry is carrying HHS's corporate/billing address with an RJCHC label attached.
**Resolution: use 325 Wellington St N, Hamilton ON L8L 0A4 for anything a family will physically attend.** The 237 Barton St E entry is an administrative artefact of the registry. Confidence HIGH — the operator's own five clinic pages beat a registry address field.

---

## ITEM 3 — ONTARIO HEALTH atHOME (HNHB)

### Ontario Health atHome — Hamilton local office
- **What it is:** the single provincial organisation that assesses for and coordinates government-funded home and community care, long-term-care placement, school health support, and community navigation. Formed by consolidating the 14 Home and Community Care Support Services organisations.
- **Who runs it:** Ontario Health atHome. Source's words on the HNHB page: *"We are Ontario Health atHome, a single organization coordinating local home and community care, long-term care placement and help finding services in the community."*
- **★ HAMILTON OFFICE ADDRESS: 211 Pritchard Road, Unit 1, Hamilton, ON, L8J 0G5** — stated on the HNHB region page under the heading "Hamilton Niagara Haldimand Brant Area Local Offices → Hamilton". Corroborated a second time on the same page in the patient-relations mailing address.
- **★ PHONE — this is a CORRECTION to Layer 1.** The HNHB page publishes:
  - **Information and Referral: 1-833-515-1234** ← the number to give a family
  - Toll-free: **1-800-810-0000**
  - Fax (patient-related information and referrals): **1-866-655-6402**
  - TTY: **711**
  - Patient relations: `patientrelations@ontariohealthathome.ca` / **1-866-790-4642 ext. 3883**
  - **Layer 1's `loc_oh_athome_hnhb` currently carries `1-866-790-4642` as THE phone number. That number is now the *patient relations* line, not intake.** The intake number is 1-833-515-1234. The `/contact/` page confirms the role of the new number: *"To contact Ontario Health atHome, seven (7) days a week, 365 days a year call 1-833-515-1234. This service will automatically direct your call to the nearest office from your calling location."*
- **All four HNHB offices** (useful because Hamilton families are sometimes routed to Burlington):
  | Office | Address |
  |---|---|
  | **Hamilton** | 211 Pritchard Road, Unit 1, Hamilton, ON, L8J 0G5 |
  | Niagara | 149 Hartzel Road, St. Catharines, ON, L2P 1N6 |
  | Haldimand-Norfolk / Brant | 195 Henry Street, Unit 4, Building 4, Brantford, ON, N3S 5C9 |
  | Burlington | 440 Elizabeth Street, 4th Floor, Burlington, ON, L7R 2M1 |
- **Catchment (source's words):** the region page is titled *"Hamilton Niagara Haldimand Brant area"*; the four-office table is the operative local breakdown. Layer 1's catchment string `Hamilton|Niagara|Haldimand|Norfolk|Brant|Burlington` is CONFIRMED correct by the office list.
- **2025-26 reorganisation — captured:** the site now brands as **Ontario Health atHome** throughout; the old regional identity survives only as a URL path (`/region/hamilton-niagara-haldimand-brant/`) and a wayfinding label ("Find my local office" / "Find my local branch" — note the site uses BOTH words, "office" on `/find-my-local-office/` and "branch" on `/contact/`, a live inconsistency). **`healthcareathome.ca/hnhb` still returns HTTP 200** (redirects into the new site) — so the legacy URL has not been retired. **No office consolidation is visible in HNHB: four offices are still listed.**
- **Disability hook:** NO-ELIGIBILITY-PROSE on the region page itself (it is a contact page). The disability hook lives on the service pages — see School Health Support Services below.
- **Ages:** all ages.
- **URLs:**
  - `https://ontariohealthathome.ca/` — LOADED-OK (200)
  - `https://ontariohealthathome.ca/sitemap.xml` — LOADED-OK (200) → 4 child sitemaps; `page-sitemap1.xml` LOADED-OK, ~200 EN pages enumerated
  - `https://www.ontariohealthathome.ca/region/hamilton-niagara-haldimand-brant/` — **LOADED-OK** ← the address/phone source
  - `https://www.ontariohealthathome.ca/contact/` — LOADED-OK
  - `https://www.ontariohealthathome.ca/find-my-local-office/` — LOADED-OK, but the office map is **JS-only** (renders as a bare list of 14 region names with no addresses; the postal-code lookup is a script widget). **The region page, not the finder, is where the addresses actually live.**
  - `https://healthcareathome.ca/hnhb` — 200 (legacy domain alive)
  - 404s from guessed slugs: `https://ontariohealthathome.ca/contact-us/` 404, `https://ontariohealthathome.ca/locations/` 404, `https://ontariohealthathome.ca/wp-sitemap.xml` 404. **Per the brief's rule these are "URL moved", and indeed the real slugs are `/contact/` and `/find-my-local-office/`.**
- **Currency evidence:** the HNHB page lists *"Annual Accessibility Status Report 2025"*, *"Multi-Year Accessibility Plan – 2025"* and *"AODA 2025 Compliance Report Submission"* as current downloads — dated 2025 documents on a live page. Sitemap `page-sitemap1.xml` served today.
- **Confidence:** HIGH.
- **New?** Organisation already in Layer 1 as `loc_oh_athome_hnhb`. **The Hamilton street address is NEW; the intake phone number is a CORRECTION.**

### Complex / paediatric care stream — status
The HNHB region page does **not** publish a separate paediatric or complex-care stream contact. Province-wide service pages exist (`/home-care/`, `/care-coordination/`, `/home-care/rapid-response-nurses/`, `/home-care/family-managed-home-care/`, `/community-care/specialized-services/therapy-rehab/`, `/community-care/community-clinics/`, `/supportive-living/…`) but none is HNHB-specific. **ANSWER: the paediatric/complex stream is not separately locally branded — it runs through the same 1-833-515-1234 intake and a care coordinator.** Recorded as a real answer. The one HNHB-specific clinical artefact found is the region's own *"Parenteral Therapy Referral (Orders)"* form, whose summary states: *"Nursing services are primarily provided in clinics, with in-home care only by exception."* — a materially important operational fact for a family expecting in-home nursing.
**Note the paediatric therapy carve-out:** OT/PT/SLP for children is largely NOT delivered by OH atHome in Hamilton — see Item 4.

---

## ITEM 4 — SCHOOL HEALTH SUPPORT SERVICES / SCHOOL-BASED REHABILITATION
**This is the sharpest, most decision-changing finding in this sub-agent's whole sweep.** The service is SPLIT between two organisations by school type, and the split is counter-intuitive.

### The split, in the sources' own words

**A. Publicly funded schools (HWDSB, HWCDSB, and the two French boards) — OT / PT / SLP is delivered by McMaster Children's Hospital, NOT by Ontario Health atHome.**
Ontario Health atHome states it plainly on `/community-care/school-supports/school-support-services/` under "Public School":
> *"Please note: Therapy services are not offered through Ontario Health atHome. If you are looking for school-based therapy services in public schools, you can find the information through the provincial Children's Treatment Centres."*
What OH atHome DOES still deliver in public schools: *"Nursing; Diet and nutrition counseling; Information and referral services; Coordination of services."*

**B. Private schools and home schooling — OT / PT / SLP IS still delivered by Ontario Health atHome.**
Same page, "Private School" and "Home Schooling" sections list: *"Nursing; Occupational therapy; Physiotherapy; Speech and language therapy; Diet and nutrition counseling; Information and referral services; Coordination of services; Personal support services."*

**So a Hamilton family's route for the same child's OT depends on whether the school is publicly funded.** This is exactly the kind of trap Antonio exists to catch.

### School Based Rehabilitation Services (SBRS) — the Hamilton delivery agent
- **What it is:** in-school OT, PT and speech-language pathology for students in publicly funded schools.
- **Who runs it:** **McMaster Children's Hospital – Ron Joyce Children's Health Centre (Hamilton Health Sciences)** — i.e. Hamilton's Children's Treatment Centre.
- **★ DATED HANDOVER EVIDENCE (the brief asked for this explicitly).** HHS's own SBRS page:
  > *"Beginning in January 2020, McMaster Children's Hospital – Ron Joyce Children's Health Centre staff will commence delivery of School-Based Rehabilitation Services (SBRS) in publically funded schools (Hamilton-Wentworth District School Board, Hamilton-Wentworth Catholic District School Board, Conseil Scolaire De District and the Conseil Scolaire De District Catholique Centre-Sud.)"*
  > *"We are committed to a smooth transition and endeavor to ensure that children and youth will not experience delays in service."*
  **Date: January 2020. Predecessor: the then-LHIN/CCAC school health support services. Successor: MCH-RJCHC.** Both named school boards the brief asked about (HWDSB and HWCDSB) are explicitly listed, plus both French boards.
- **Catchment (source's words):** the four named boards — *"Hamilton-Wentworth District School Board, Hamilton-Wentworth Catholic District School Board, Conseil Scolaire De District and the Conseil Scolaire De District Catholique Centre-Sud."*
- **Disability hook (QUOTED):** *"School Based Rehabilitation Services provides access to occupational therapy, physiotherapy, and speech-language pathology services for students with rehabilitation/habilitation needs. These services are provided in-school help students attend school, participate in school routines, and receive instruction in publicly funded education settings."* (sic — the typo is in the source).
- **Ages:** *"school aged children and youth"*.
- **Cost:** not stated on the page; it is an OHIP-funded provincial service — no fee mentioned anywhere. LOW-confidence on cost, HIGH that no fee is advertised.
- **★ How to apply — and the trap:** *"All new referrals for School Based Rehabilitation Services will continue to be done by the child's home school through the Intake team at RJCHC. Please talk to your child's teacher or principal about referrals for School Based Rehabilitation Services."* **Parents cannot self-refer for public-school SBRS — the school must refer.** (Contrast: for home schooling, OH atHome says *"Parents and families can refer directly to Ontario Health atHome."*)
- **★ Contact:** SBRS Intake Team **905-521-2100 ext. 77950**; Fax **905-577-8029**; **Ron Joyce Children's Health Centre, 325 Wellington St N, Hamilton ON L8L 0A4**. Hours: *"Monday and Friday 8:00 a.m. to 6:00 p.m.; Tuesday, Wednesday, Thursday 8:00 a.m. to 7:30 p.m."* — from the SBRS page's own Contact Us block.
- **URLs:** parent `https://www.hamiltonhealthsciences.ca/sitemap.xml` LOADED-OK → `page-sitemap.xml` LOADED-OK (`lastmod 2026-08-17`, i.e. two days ago). Child `https://www.hamiltonhealthsciences.ca/mcmaster-childrens-hospital/areas-of-care/developmental-pediatrics-and-rehabilitation/school-based-rehabilitation-services/` — **LOADED-OK**. OH atHome side: `https://www.ontariohealthathome.ca/community-care/school-supports/school-support-services/` — **LOADED-OK**.
  - 404s from guessed slugs (recorded, not treated as absence): `https://www.ontario.ca/page/school-based-rehabilitation-services` 404, `https://www.ontario.ca/page/childrens-treatment-centres` 404, `https://www.hamiltonhealthsciences.ca/ron-joyce-childrens-health-centre/` 404, `https://www.hamiltonhealthsciences.ca/areas-of-care/childrens-health/school-based-rehabilitation/` 404. All four resolved via the sitemap — **method: sitemap enumeration, not search.**
- **Currency evidence:** the HHS page sitemap carries `<lastmod>2026-08-17T21:20:59+00:00</lastmod>`. NB the SBRS page body itself is written in the future tense of January 2020 and has not been rewritten since — so the page is *served* current but its prose is six years old. **NEEDS-BROWSER / follow-up: confirm SBRS is still with RJCHC in 2026 and has not moved again.** Confidence that it is: HIGH, because the page is still linked from the live nav and the intake extension is published in the current Contact Us block.
- **Confidence:** HIGH on who/where/how; MEDIUM-HIGH on "still true in 2026".
- **New?** YES — Layer 1 has no SBRS row and no school-based rehab row for Hamilton.

### OH atHome School Health Support Services — eligibility (all three school types)
Identical prose for public, private and home school:
> *"Has a valid Ontario health card; Is registered as a student at a school as defined under the Education Act; Would experience a significant disruption in school attendance, instruction or participation without the support of this program."*
Home schooling adds: *"Has a valid letter of satisfactory instruction from their local school or local school board."*
Priority rule (source's words): *"These supports are provided on a priority-needs basis and children with complex needs requiring assistance in order to safely attend school are the top priority."*
Referral for public/private: *"A referral from the student's school principal or special education representative is required. Parents may contact either the school or Ontario Health atHome to begin the process. Eligible services will not be initiated until a referral is received from the school and an assessment and care plan have been completed by a care coordinator."*
Home school referral phone: **1-833-515-1234**.
**New?** YES.

---

## BONUS FINDS AT RJCHC (turned up while chasing Items 1 and 4 — all NEW, all high value)

### Technology Access Clinic (TAC) — the ADP AAC clinic, adults AND children
This is the operational identity behind the ADP registry's bare "Hamilton Health Sciences Corp / Communication Aids (Clinics)" line.
- **What it is:** *"The Technology Access Clinic (TAC) provides augmentative and alternative communication (AAC) services for children and adults whose speech does not meet their face-to-face communication needs. TAC also serves children and adults whose handwriting does not meet their written communication needs due to a physical disability."*
- **★ Catchment IN THE SOURCE'S WORDS:** *"TAC serves residents of the Greater Hamilton Area, Brant and Haldimand-Norfolk Counties as well as adults who live in Burlington."* ← note the asymmetry: Burlington **adults only**.
- **Ages:** children AND adults — **explicitly not paediatric-only**, despite living inside a children's hospital. This corrects the natural assumption.
- **Disability hook (QUOTED readiness criteria):** *"Non-speaking or limited speech but independently communicates using at least 10 symbols (e.g. pictures, signs) across 3 topics… with 2 people"* / *"Speaking but speech is rarely understood due to a speech sound disorder"* / *"Physical or visual impairment(s) that limit their ability to use a communication aid"*. Plus a gate: *"Current (not future) unmet home or community communication needs (not only school)"* ← **a school-only communication need does not qualify.**
- **★ THE MONEY TRAP, quoted twice on the page:** *"If you purchase a communication device (including an iPad with a communication app) before your TAC assessment, you will not be able to receive reimbursement for it through the Assistive Devices Program (ADP). ADP requires that an individualized assessment is completed to determine the most appropriate technology and vocabulary layout in order to access funding for a communication aid."* and *"TAC can only recommend funding for communication systems approved by ADP."* **This single fact can save a family thousands of dollars and is exactly the proactive, unasked-for thing Antonio should surface.**
- **Who can refer:** *"TAC accepts referrals from parents or caregivers, clinicians and physicians"* — **parents CAN self-refer here** (unlike SBRS).
- **Contact:** Ron Joyce Children's Health Centre, **325 Wellington St N, Hamilton ON L8L 0A4, Level 2**; **905-521-2100 ext. 77833**; Fax 905-521-4964; **tacinfo@hhsc.ca**; Mon–Fri 7:30 a.m.–5:30 p.m. Appointment changes: 905-521-2100 ext. 44446.
- **URL:** `…/developmental-pediatrics-and-rehabilitation/technology-access-clinic/` — LOADED-OK.
- **Confidence:** HIGH. **New?** YES.

### Adult Complex Wheelchair and Seating Clinic — the ADP mobility AUTHORIZER for Hamilton adults
The ADP registry publishes vendors but **not** mobility authorizers. This page names the authorizer.
- **Who runs it:** Hamilton Health Sciences, Rehabilitation / Outpatient Services.
- **★ Relocation, stated on the page:** *"Please note, the Adult Complex Wheelchair and Seating Clinic has moved across Wellington Street to the Ron Joyce Children's Health Centre."* — so the **adult** seating clinic now sits inside the **children's** health centre. Address **325 Wellington St N, Hamilton ON L8L 0A4**, 905-521-2100.
- **What it does:** *"This service focuses on the prescription of power wheelchairs, manual wheelchairs, and postural seating supports (modular and custom), including facilitating access to funding through the Assistive Device Program."* Care list includes *"Assistive Device Program application authorization"*.
- **★ Authorizer status, quoted:** *"The OTs in the seating clinic are registered authorizers for ADP and will complete the funding forms for you."*
- **★ Vendor-choice rule, quoted — a real constraint families are not told:** *"you will be asked to identify a vendor with whom you wish to work. The only exception to this choice is if you require a power chair with powered seating options (tilt, recline, power legs) in which case you are limited to the vendor selected by the Ministry of Health."*
- **★ ODSP interaction, quoted:** *"ADP covers a percentage of the cost and you are responsible for the balance… Clients who are ODSP recipients are fully covered for most equipment."* ← direct `program_interactions` candidate (ADP × ODSP).
- **Staffing:** *"staffed by Occupational Therapists who are registered with the College of Occupational Therapists of Ontario and an Occupational Therapist/Physiotherapist Assistant."*
- **URL:** `https://www.hamiltonhealthsciences.ca/areas-of-care/rehabilitation/outpatient/adult-complex-wheelchair-and-seating-clinic/` — LOADED-OK.
- **Confidence:** HIGH. **New?** YES. **Answers the brief's "Hamilton mobility/seating clinic" question for ADULTS**, where the ADP registry only revealed the paediatric-hospital entry.

### HHS Audiology Clinic — Infant Hearing Program regional diagnostic centre
- **Who runs it:** Hamilton Health Sciences, at Ron Joyce Children's Health Centre.
- **★ Catchment IN THE SOURCE'S WORDS:** *"We are the regional diagnostic centre for the Infant Hearing Program for Hamilton, Brantford, Niagara, Haldimand and Norfolk."* ← **this directly extends Layer 1's existing `prog_infant_hearing` row with the Hamilton delivery agent.**
- Referral catchment for general audiology is wider: *"We serve anyone in Ontario."*
- **Services:** *"a full service clinic that provides testing and dispensing, for people of all ages… hearing tests; hearing aid sales; repairs and services"*. **All ages, not paediatric-only.**
- **Cost:** *"You do not have to pay for the hearing test. It is paid for by OHIP."* Hearing aids are purchased, with *"the cost of the hearing aids including payment choices (including help from the government)"* discussed at the evaluation; 40-day trial.
- **How to apply:** *"Please ask your family doctor to call our department or fax in a referral."* Physician-gated.
- **Contact:** RJCHC, 325 Wellington St N, Hamilton ON L8L 0A4, **Level 2**; **905-521-7951**; Fax 905-521-4994; Mon–Fri 8:00–4:30, *"Closed between 12:00 noon and 1:00 p.m."*
- **URL:** `…/mcmaster-childrens-hospital/areas-of-care/services/audiology-clinic/` — LOADED-OK.
- **Confidence:** HIGH. **New?** YES.

### Children's Developmental Rehabilitation Program (CDRP)
- **What it is:** *"Children's Developmental Rehabilitation Program (CDRP) provides services to children and youth from birth to 19 years old who experience functional limitations due to neurological or developmental issues in the Greater Hamilton Area."*
- **Catchment (source's words):** *"in the Greater Hamilton Area"*. **Ages:** *"birth to 19 years old"*.
- **Disability hook (QUOTED):** *"who experience functional limitations due to neurological or developmental issues"*; opening line — *"Are you concerned that your child has difficulty doing activities of daily living, such as moving around, communicating, playing by themselves, playing with other children, toileting, dressing, bathing, or eating?"*
- **Team:** PT, OT, OTA/PTA, S-LP, Communication Disorder Assistant, Early Childhood Resource Specialist, Therapeutic Recreationist, Social Worker, Developmental Pediatrician.
- **Distinctive services worth carrying:** *"balance bike training; choir; climbing wall, scootering and magic group; constraint therapy; feeding programs; Motion Lab; Moving on Teen Independence Program; pressure mapping; Recreational Therapy - learn to skate; serial casting; splinting; social thinking groups; speech groups; Youth Advisory Committee; 24-hour postural care"*.
- **Contact:** RJCHC, 325 Wellington St N, Hamilton ON L8L 0A4; **905-521-2100 ext. 77950** (same intake extension as SBRS); Fax 905-577-8029. Therapeutic Recreationist: **905-521-2100 ext. 74482**. Referral forms published for both family and professional — **so families can self-refer.**
- **URL:** `…/developmental-pediatrics-and-rehabilitation/childrens-developmental-rehabilitation-program/` — LOADED-OK.
- **Confidence:** HIGH. **New?** YES.

### Other RJCHC / MCH programmes enumerated from the sitemap (leads, not yet verified — for the parent finder)
From `https://www.hamiltonhealthsciences.ca/page-sitemap.xml` (LOADED-OK, `lastmod 2026-08-17`), under Developmental Pediatrics & Rehabilitation and Pediatrics:
`smartstart-hub` · `preschool-communication-services` · `infant-parent-program` · `cleft-lip-palate-program` · `spina-bifida-clinic` (and Acquired Spinal Cord Injury clinic) · `spasticity-clinic` · `neuromuscular-clinic` · `neurodiagnostics-clinic` · `developmental-pediatrics-clinic` · `specialized-developmental-behaviour-services` · `autism-spectrum-disorder-diagnostic-hub` · `support-and-care-for-complex-autism-and-neurodevelopmental-disorders` · `feeding-swallowing-clinic` · `extensive-needs-service` · `child-advocacy-and-assessment-program` · `pediatric-chronic-pain` · `ophthalmology-clinic` · `voice-clinic` · `childrens-exercise-and-nutrition-centre` · `quality-of-life-and-advanced-care-program`.
Adult side: `areas-of-care/rehabilitation/outpatient/prosthetics-orthotics/` (with its own `funding/` child page — likely ADP-relevant) · `acquired-brain-injury-services` · `regional-rehabilitation-centre`.
**SmartStart Hub and the ASD Diagnostic Hub and Extensive Needs Service are the three I would chase next** — all are named provincial programmes with a Hamilton delivery agent, exactly this finder's remit. Handing them to the parent rather than expanding scope.

## ITEM 5 — VISION / HEARING / DEAF-SERVING BODIES

### Canadian Hearing Services — Hamilton (partial; ADP-registry-sourced so far)
- **Address:** **unit 119, 50 Dunburn St S, Hamilton ON L8P 4W3** · **Phone: 905-522-0755** · registry email `SGreeff@chs.ca`
- **ADP registrations held:** `Hearing Aids` AND `Telecommunication Device` (TTY) — CHS is one of only two Hamilton sites registered for TTY, the other being HHS/RJCHC.
- **Source:** `hearing_aids_vendors_en_march_2026.csv` + `telecommunication_device_vendors_en_march_2026.csv`, both LOADED-OK, both `last_modified 2026-03-25`.
- **Currency evidence:** a ministry registry refreshed March 2026 that still lists the Dunburn St address is dated evidence the office is operating. To be corroborated from chs.ca.
- **New?** YES — no CHS row in Layer 1.

### CNIB — Hamilton
- **Registry finding (negative):** regex scan for `CNIB` across all 8 downloaded ADP registries returned **zero rows province-wide**. CNIB is not an ADP visual-aid vendor anywhere in Ontario.
- (chs.ca / cnib.ca verification in progress)

---

# HUNT RECORD

(in progress — see final version)
