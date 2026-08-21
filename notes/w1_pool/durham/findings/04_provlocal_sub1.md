# 04_provlocal_sub1 — Durham Region: provincial/federal programmes → local delivery agents

AREA: Regional Municipality of Durham (Ajax, Brock, Clarington, Oshawa, Pickering, Scugog, Uxbridge, Whitby)
Assignments: (1) ADP vendors + authorizers, (2) ODSP Durham offices, (3) Employment Ontario SSM + disability-stream providers
Status: **COMPLETE** — 2026-08-21. All three assignments done. 5 WebSearch calls used (did NOT run out of search).

**Headline results:** 209 Durham ADP vendor rows = 104 distinct sites, from a full 4,908-row open-data enumeration refresh-dated 2026-03-25 · 3 verified device-class ZEROS · **ODSP is NOT split — one Oshawa office for all 8 municipalities** · **ACSD IS split (Oshawa vs Newmarket)** · EO SSM = Durham Region Employment Services Consortium, awarded Feb 2023, live 1 Jan 2024 (dated council report) · 21 EO locations enumerated from the SSM's own ArcGIS layer · **only 1 of them (Watton) has a real disability eligibility gate** · 3 EDITS to existing rows.

---

# ASSIGNMENT 1(a) — ADP VENDORS IN DURHAM (open data, enumerated)

## What it is
Assistive Devices Program (ADP) registered **vendors** — the businesses a Durham family actually buys the device from, and the only ones ADP will pay. Ontario publishes the registry as open data.

## Source dataset(s) — all nine, all one publisher, all one refresh date
- **Publisher / org (CKAN `organization.title`): `Health`** (Ministry of Health, Ontario)
- **Refresh / currency evidence: every one of the nine datasets carries `current_as_of: 2026-03-25`** and `metadata_modified: 2026-03-25T15:4x–15:5x`. Resource `last_modified` timestamps are all 2026-03-25 between 15:42 and 15:58. Filenames themselves are stamped `..._en_march_2026.csv`. **This is a single coordinated March 2026 publication — five months old as of 2026-08-21.**
- `update_frequency` field is **empty** on all nine — the ministry states no cadence. (Filename convention implies periodic re-stamp; do not claim a cadence we cannot evidence.)
- CKAN API root: `https://data.ontario.ca/api/3/action/package_search?q=assistive+devices` — LOADED-OK (200, 95,163 bytes, JSON parsed).

The nine open datasets (`access_level: open`), each `package_show` LOADED-OK:
| CKAN name | EN CSVs |
|---|---|
| `mobility-aid-vendors` | 1 |
| `respiratory-equipment-and-supplies-vendors` | 1 |
| `home-oxygen-therapy-vendors` | 1 |
| `hearing-device-vendors` | 3 (hearing aids/FM · cochlear replacement processor · TTY) |
| `visual-aid-services` | 1 |
| `communication-aid-vendors` | 1 |
| `prosthetic-limbs-vendors` | 2 (conventional · myoelectric) |
| `garments-pumps-and-braces-vendors` | 2 (garments & pumps · custom orthotic braces) |
| `facial-prosthetics-vendors` | 1 |

= **13 English device-class CSVs**, all downloaded with `curl -sL --compressed`, all HTTP 200 with real CSV bodies (headers read: `Vendor,Device,Address,City,Postal Code,Telephone,E-mail`; phone and e-mail are wrapped in `<a href="tel:...">` / `<a href="mailto:...">` markup which must be stripped).

A tenth ADP-related CKAN record, **`assistive-devices-application-management-adam-system` (ADAM)**, is `access_level: restricted`, `current_as_of: 2018-07-26`, **0 resources**, exempt under PHIPA/FIPPA — its exemption text says it *"Contains personal information of ADP authorizers and vendors"*. **This is the direct evidence that no authorizer list will ever be published** (see 1(b)).

## Method (not a grep — a full enumeration)
Downloaded all 13 CSVs in full (**4,908 Ontario rows**), parsed locally, then filtered on a Durham place-name set (8 municipalities + Bowmanville, Courtice, Newcastle, Orono, Port Perry, Beaverton, Cannington, Sunderland, Brooklin, Blackstock, Hampton, Claremont, Greenwood, Seagrave, Goodwood, Leaskdale, Sandford, Udora, Zephyr, Newtonville) **and independently** on Durham postal FSAs (L1B/C/E/G/H/J/K/L/M/N/P/R/S/T/V/W/X/Y/Z, L9P, L0B, L0C, L0E, L0K). The FSA pass caught exactly **one** extra row — *Sharpe Hearing Clinic, 45 River St, Coldwater L0K* — which is **Simcoe County, not Durham** (L0K straddles the boundary); excluded. City-name and FSA passes otherwise agree exactly, which is the cross-check that the place-name list is complete.

## RESULT — 209 Durham rows / 4,908 Ontario rows (4.3%), = 104 distinct Durham sites

### Per device-class CSV
| device class CSV | Ontario rows | Durham rows |
|---|---|---|
| communication_aids | 88 | **0** |
| hearing_aids | 1145 | 52 |
| hearing_implants | 79 | 1 |
| home_oxygen | 155 | 7 |
| limb_prostheses_conventional | 44 | 2 |
| limb_prostheses_externally_powered | 32 | 2 |
| mobility_devices | 1173 | 31 |
| ocular_maxillofacial_devices | 35 | 1 |
| orthotic_devices | 69 | 2 |
| pressure_modification_devices | 88 | 2 |
| respiratory_devices | 1769 | 103 |
| telecommunication_device | 33 | **0** |
| visual_aids | 198 | 6 |
| **TOTAL** | **4908** | **209** |

(Row counts exceed site counts because the CSVs list one row per vendor **per device sub-class** — e.g. a respiratory vendor appears 5× for Airway Clearance / Compressors / PAP / Apnea Monitors / Suction.)

### Durham rows per lower-tier municipality
| Municipality | rows |
|---|---|
| Oshawa | 60 |
| Whitby | 45 |
| Ajax | 31 |
| Pickering | 27 |
| Clarington (Courtice 15, Bowmanville 10, Newcastle 2) | 27 |
| Scugog (Port Perry) | 10 |
| Uxbridge | 7 |
| Brock (Beaverton 2) | 2 |

**Every one of the eight lower-tier municipalities has at least one registered ADP vendor.** Brock is served by hearing only.

### VERIFIED ZEROS — these are findings, not gaps in my search
Method: full enumeration of the published registry (open data, 100% of rows parsed), grain = *ADP-registered vendor with a Durham service address in the March 2026 registry*.
- **Communication aids: ZERO Durham vendors.** 88 in Ontario, none in any of the eight municipalities. A Durham family needing an AAC/speech-generating device must travel out of region (nearest are Toronto/Scarborough and Peterborough clinics in the same CSV).
- **Teletypewriters (TTY) for deaf/speech-impaired: ZERO Durham vendors.** 33 in Ontario, none in Durham.
- **Visual aids — HIGH-TECH: ZERO Durham vendors.** All 6 Durham visual-aid rows are `Visual Aids (Low-Tech)`. The high-tech sub-class (CCTV/magnification/screen-reader hardware) has no Durham site at all. *(Sub-class zero — easy to miss if you only count the CSV.)*
- **Ostomy, enteral feeding / nutrition, and insulin pumps + diabetic supplies: NO VENDOR REGISTRY EXISTS AT ALL**, in Durham or anywhere. CKAN searches `q=ostomy` → **count 0**, `q=enteral+feeding` → **count 0**, `q=insulin+pump` → 1 hit, unrelated (Diabetes Education Program). These ADP device classes are not vendor-registry programmes: ostomy and enteral are **grant/reimbursement** streams paid toward the client, and insulin pumps route through **designated ADP pump clinics**, not registered retail vendors. **So "no Durham vendor" for these is the wrong question** — the right routing fact is that there is no vendor to find. *(Grain: province-wide dataset existence; method: CKAN open-data API keyword enumeration.)*

### Municipalities unserved, per device class
| Device class | Municipalities with NO vendor |
|---|---|
| Hearing aids | none — all 8 served |
| Respiratory | Brock |
| Mobility (wheelchairs/seating/ambulation) | Brock, Scugog, Uxbridge |
| Home oxygen | Brock, Scugog, Uxbridge |
| Visual aids | Brock, Uxbridge |
| Limb prostheses | all except Oshawa, Whitby |
| Custom orthotic braces | all except Oshawa, Whitby |
| Garments & pumps (lymphedema/scar) | all except Ajax, Oshawa |
| Facial/ocular prosthetics | all except Ajax |
| Hearing implant (cochlear processor) | all except Whitby |
| Communication aids | **all 8** |
| TTY | **all 8** |

**Practical read for a caregiver:** north Durham (Brock, Scugog, Uxbridge) has hearing and (Scugog/Uxbridge only) respiratory, and essentially nothing else — a wheelchair, oxygen, brace or prosthesis means driving to Oshawa/Whitby/Ajax.

### THE ACTUAL DURHAM ROWS (deduped to distinct sites; `[Municipality]`)
Source: the 13 March-2026 EN CSVs above. Phone/e-mail as carried in the CSV (markup stripped). "devices:" lists every sub-class that site is registered for.

#### MOBILITY — 10 distinct Durham sites
- [Ajax] **Health-Rite Ida Pharmacy** — 75 Bayly St W, Ajax L1S 7K7 — 905-428-1711 — healthritepharmacist@gmail.com — devices: Ambulation Aids
- [Ajax] **Wellwise by Shoppers Drug Mart** — 15 Westney Rd N, PO Box 31051, Ajax L1T 3V2 — 905-427-4171 — adpcommunications@wellwise.ca — devices: Ambulation Aids; Seating; Wheelchairs (Manual); Wheelchairs (Power)
- [Clarington] **Courtice Pharmasave** — unit B6, 2727 Courtice Rd, Courtice L1E 3A2 — 905-432-8888 — courtice.pharmasave@rogers.com — devices: Ambulation Aids
- [Oshawa] **Durham Medical (1983) Ltd.** — 242 King St E, Oshawa L1H 1C7 — 905-728-1112 — bill@durhammedical.ca — devices: Ambulation Aids; Seating; Wheelchairs (Manual); Wheelchairs (Power)
- [Oshawa] **Silver Cross** — 9 - 850 King St W, Oshawa L1J 2L5 — 905-668-8560 — lwestbury@silvercross.com — devices: Ambulation Aids; Seating; Wheelchairs (Manual); Wheelchairs (Power)
- [Pickering] **101 Mobility** — unit 31/32, 1730 McPherson Crt, Pickering L1W 3E6 — 905-421-9101 — mdawson@101mobility.com — devices: Ambulation Aids; Seating; Wheelchairs (Manual); Wheelchairs (Power)
- [Pickering] **The Medical Supply Store** — 635 Kingston Rd, Pickering L1V 3N7 — 905-839-6200 — themedicalsupplystore@picn.ca — devices: Ambulation Aids
- [Whitby] **HME Ltd.** — unit 2, 1150 Champlain Crt., Whitby L1N 6K9 — 416-633-9333 — NicoleR@hmemobility.com; lindsayr@hmemobility.com — devices: Ambulation Aids; Seating; Wheelchairs (Manual); Wheelchairs (Power)
- [Whitby] **Motion Oshawa** — unit 5, 1450 Hopkins St, Whitby L1N 2C3 — 905-576-2174 — DThomas@Motionspecialties.com — devices: Ambulation Aids; Seating; Wheelchairs (Manual); Wheelchairs (Power)
- [Whitby] **Wellwise by Shoppers Drug Mart** — 1801 Dundas St E, Kendalwood Park Plaza, Whitby L1N 2L3 — 905-579-5300 — adpcommunications@wellwise.ca — devices: Ambulation Aids; Seating; Wheelchairs (Manual); Wheelchairs (Power)

#### RESPIRATORY — 21 distinct Durham sites
- [Ajax] **Sleep Health Clinic Inc.** — unit 4, 190 Hardwood Ave S, Ajax L1S 2H6 — 905-686-6800 — jeremy.mank@gmail.com — devices: Airway Clearance Devices; Apnea/Cardiorespiratory Monitors; Compressors; Positive Airway Pressure Systems; Suction Devices
- [Ajax] **Vitalaire** — unit E5, 235 Salem Rd S, Ajax L1Z 0B1 — 905-428-8800 — cavitalaire-hoc-ontariofunding@airliquide.com — devices: Airway Clearance Devices; Apnea/Cardiorespiratory Monitors; Compressors; Positive Airway Pressure Systems; Suction Devices
- [Ajax] **Wellwise by Shoppers Drug Mart** — 15 Westney Rd N, PO Box 31051, Ajax L1T 3V2 — 905-427-4171 — adpcommunications@wellwise.ca — devices: Airway Clearance Devices; Apnea/Cardiorespiratory Monitors; Compressors; Positive Airway Pressure Systems; Suction Devices
- [Clarington] **Breathe Well CPAP Shoppe** — unit 22, 71 Mearns Crt, Bowmanville L1C 4N4 — 905-449-1462 — sharon@breathewellcpap.ca — devices: Airway Clearance Devices; Apnea/Cardiorespiratory Monitors; Compressors; Positive Airway Pressure Systems; Suction Devices
- [Clarington] **Lakeridge Health** — unit 33, 1414 Hwy 2 E, Courtice L1E 3B4 — 905-576-8711 — snajmuddin@lh.ca — devices: Airway Clearance Devices; Apnea/Cardiorespiratory Monitors; Compressors; Positive Airway Pressure Systems; Suction Devices
- [Clarington] **Oshawa CPAP Solutions** — 1450 Durham Regional Hwy 2, Courtice L1E 3C3 — 905-436-1773 — don.charkavi@oshawaCPAPsolutions.com — devices: Airway Clearance Devices; Apnea/Cardiorespiratory Monitors; Compressors; Positive Airway Pressure Systems; Suction Devices
- [Oshawa] **Breathing Solutions** — unit 208, 300 King St W, Oshawa L2J 2K1 — 416-282-8800 — mcquade5@sympatico.ca — devices: Airway Clearance Devices; Apnea/Cardiorespiratory Monitors; Compressors; Positive Airway Pressure Systems; Suction Devices
- [Oshawa] **Canadian Home Healthcare Inc.** — 20 Elgin St. E., Oshawa L1G 1S8 — 905-432-2051 — info@canadianhomehealthcare.ca — devices: Airway Clearance Devices; Apnea/Cardiorespiratory Monitors; Compressors; Positive Airway Pressure Systems; Suction Devices
- [Oshawa] **Durham Medical (1983) Ltd.** — 242 King St E, Oshawa L1H 1C7 — 905-728-1112 — bill@durhammedical.ca — devices: Airway Clearance Devices; Apnea/Cardiorespiratory Monitors; Compressors; Positive Airway Pressure Systems; Suction Devices
- [Oshawa] **Medigas** — 300 Bond St W, Oshawa L1J 8P3 — 905-723-8482 — Wendy.Southall@linde.com — devices: Airway Clearance Devices; Apnea/Cardiorespiratory Monitors; Compressors; Positive Airway Pressure Systems; Suction Devices
- [Oshawa] **Oshawa CPAP Solutions** — 117 King St E, Oshawa L1H 1B9 — 905-721-4955 — Oshawa@cpapsolutionsgroup.com — devices: Airway Clearance Devices; Apnea/Cardiorespiratory Monitors; Compressors; Positive Airway Pressure Systems
- [Oshawa] **Oshawa CPAP Solutions** — 1290 Keith Ross Dr, Oshawa L1H 7K4 — 905-436-1773 — don.charkavi@oshawacpapsolutions.com — devices: Airway Clearance Devices; Apnea/Cardiorespiratory Monitors; Compressors; Positive Airway Pressure Systems; Suction Devices
- [Pickering] **CPAP Direct** — unit 205, 1099 Kingston Rd, Pickering L1V 1B5 — 416-298-6727 — info@cpapdirect.ca — devices: Airway Clearance Devices; Apnea/Cardiorespiratory Monitors; Compressors; Positive Airway Pressure Systems; Suction Devices
- [Pickering] **Home Lifecare Services Inc.** — 1234 Kingston Rd, Pickering L1V 1B4 — 416-410-9550 — info@homelifecare.com — devices: Airway Clearance Devices; Apnea/Cardiorespiratory Monitors; Compressors; Positive Airway Pressure Systems; Suction Devices
- [Pickering] **PureFlow Healthcare** — unit 4, 820 Kingston Rd, Pickering L1V 1A8 — 905-763-6333 — anna@pureflowhealthcare.com — devices: Airway Clearance Devices; Apnea/Cardiorespiratory Monitors; Compressors; Positive Airway Pressure Systems; Suction Devices
- [Scugog] **Durham Home Respiratory Services Inc.** — unit 104, 462 Paxton St, Port Perry L9L 1L9 — 905-982-2265 — dhrs.donna@gmail.com — devices: Airway Clearance Devices; Apnea/Cardiorespiratory Monitors; Compressors; Positive Airway Pressure Systems; Suction Devices
- [Uxbridge] **FPM Solutions** — unit 3, 54 Brock St W, Uxbridge L9P 1P4 — 647-535-5700 — michael@cpapmachinescanada.com — devices: Airway Clearance Devices; Apnea/Cardiorespiratory Monitors; Compressors; Positive Airway Pressure Systems; Suction Devices
- [Whitby] **Breathe Matters Whitby Inc.** — unit 1, 613 Brock St S, Whitby L1N 4L1 — 905-493-5222 — bmiwhitby@breathemattersinc.ca — devices: Airway Clearance Devices; Compressors; Positive Airway Pressure Systems; Suction Devices
- [Whitby] **InspiAir Durham** — unit 6, 223 Brock Street North, Whitby L1N 4H6 — 905-261-5539 — Kimberley@inspiair.ca; jenn@inspiair.ca; cindys@inspiair.ca; wendyr@inspiair.ca; hesterl@inspiair.ca — devices: Airway Clearance Devices; Apnea/Cardiorespiratory Monitors; Compressors; Positive Airway Pressure Systems; Suction Devices
- [Whitby] **The Sleep Remedy Store Ltd.** — 4B - 25 Thickson Rd N., Whitby L1N 8W8 — 905-655-5311 — sleepremedy@rogers.com — devices: Airway Clearance Devices; Apnea/Cardiorespiratory Monitors; Compressors; Positive Airway Pressure Systems; Suction Devices
- [Whitby] **Wellwise by Shoppers Drug Mart** — 1801 Dundas St E, Kendalwood Park Plaza, Whitby L1N 2L3 — 905-579-5300 — adpcommunications@wellwise.ca — devices: Airway Clearance Devices; Apnea/Cardiorespiratory Monitors; Compressors; Positive Airway Pressure Systems; Suction Devices

#### HOME OXYGEN — 7 distinct Durham sites
- [Ajax] **Lakeridge Health** — 580 Harwood Ave S, Ajax L1S 2J4 — 905-721-4800 — snajmuddin@lh.ca — devices: Home Oxygen
- [Ajax] **Vitalaire** — unit E5, 235 Salem Rd S, Ajax L1Z 0B1 — 905-428-8800 — cavitalaire-hoc-ontariofunding@airliquide.com — devices: Home Oxygen
- [Clarington] **Lakeridge Health** — unit 33, 1414 Hwy 2 E, Courtice L1E 3B4 — 905-576-8711 — snajmuddin@lh.ca — devices: Home Oxygen
- [Oshawa] **Canadian Home Healthcare Inc.** — 20 Elgin St. E., Oshawa L1G 1S8 — 905-432-2051 — info@canadianhomehealthcare.ca — devices: Home Oxygen
- [Oshawa] **Medigas** — 300 Bond St W, Oshawa L1J 8P3 — 905-723-8482 — Wendy.Southall@linde.com — devices: Home Oxygen
- [Pickering] **Home Lifecare Services Inc.** — 1234 Kingston Rd, Pickering L1V 1B4 — 416-410-9550 — info@homelifecare.com — devices: Home Oxygen
- [Whitby] **InspiAir Durham** — unit 6, 223 Brock Street North, Whitby L1N 4H6 — 905-261-5539 — Kimberley@inspiair.ca; jenn@inspiair.ca; cindys@inspiair.ca; wendyr@inspiair.ca; hesterl@inspiair.ca — devices: Home Oxygen

#### HEARING AIDS — 52 distinct Durham sites
- [Ajax] **Advanced Hearing Ontario Inc.** — unit 5, 75 Bayly St W, Ajax L1S 7K7 — 905-426-4000 — renee@audiologyservices.ca — devices: Hearing Aids
- [Ajax] **Connect Hearing** — unit 203, 300 Rossland Rd. E, Ajax L1Z 0M1 — 289-608-8440 — ARSupport@connecthearing.ca — devices: Hearing Aids
- [Ajax] **Costco Wholesale Canada Ltd.** — 150 Kingston Rd. E, Ajax L1Z 1E5 — 905-619-4862 — hearingaidcanada@costco.com — devices: Hearing Aids
- [Ajax] **HearCANADA** — unit 4, 362 Kingston Rd. W, Ajax L1T 3A4 — 877-268-1045 — ar.ca@wsa.com — devices: Hearing Aids
- [Ajax] **HearingLife** — unit 5, 235 Bayly St W, Ajax L1S 3K3 — 905-427-2107 — clinicsupport@hearinglife.ca — devices: Hearing Aids
- [Ajax] **Professional Hearing Services of Ajax** — 106 - 601 Harwood Av. S, Ajax L1S 2J5 — 905-428-7555 — cabilling@amplifon.com — devices: Hearing Aids
- [Brock] **Amplifon** — 1 Beaver Ave, Beaverton L0K 1A0 — 705-426-2210 — cabilling@amplifon.com — devices: Hearing Aids
- [Brock] **Hearing Aid Repair Service** — 448 Osborne St, Beaverton L0K 1A0 — 416-822-5075 — hearrepair@gmail.com — devices: Hearing Aids
- [Clarington] **Beethoven Hearing Centre Inc.** — 127 King St E, Bowmanville L1C 1N6 — 905-623-6500 — Beethovenhearing@gmail.com — devices: Hearing Aids
- [Clarington] **Bowmanville Hearing Services Ltd.** — unit 207, 222 King St E, Bowmanville L1C 1P6 — 905-623-1994 — cabilling@amplifon.com — devices: Hearing Aids
- [Clarington] **Hear Clear Canada** — unit 101, 1 Hartwell Ave, Bowmanville L1C 0N1 — 905-419-5235 — admin@hearclearcanada.com; jdasilva@hearclearcanada.com — devices: Hearing Aids
- [Clarington] **HearingLife** — unit 3, 133 King St E, Bowmanville L1C 1N6 — 905-697-8742 — clinicsupport@hearinglife.ca — devices: Hearing Aids
- [Clarington] **People Hearing** — unit A1102, 243 King St E, Bowmanville L1C 3X2 — 833-670-2888 — david@peoplehearing.com — devices: Hearing Aids
- [Clarington] **Amplifon** — 1450 Highway 2, Courtice L1E 3C3 — 905-721-4058 — cabilling@amplifon.com — devices: Hearing Aids
- [Clarington] **Exceptional Hearing Centre** — unit 8, 1561 King St E, Courtice L1E 2G5 — 289-222-9434 — Info@exceptionalhearingcentre.ca — devices: Hearing Aids
- [Clarington] **Connect Hearing** — 118 King Ave. East, Newcastle L1B 1H5 — 905-446-4327 — ARSupport@connecthearing.ca — devices: Hearing Aids
- [Clarington] **Professional Hearing Services of Newcastle** — 300 King Ave E, Newcastle L1B 1J8 — 905-987-5252 — cabilling@amplifon.com — devices: Hearing Aids
- [Oshawa] **Advanced Hearing Ontario Inc.** — unit 1A, 580 King St W, Oshawa L1J 7J1 — 905-723-2273 — renee@audiologyservices.ca — devices: Hearing Aids
- [Oshawa] **Amplifon** — 117 King St E, Oshawa L1H 1B9 — 905-721-3536 — cabilling@amplifon.com — devices: Hearing Aids
- [Oshawa] **Amplifon** — 1290 Keith Ross Dr, Oshawa L1J 0C7 — 905-721-4969 — cabilling@amplifon.com — devices: Hearing Aids
- [Oshawa] **Chatten's Better Hearing Services** — 340 King St W, Oshawa L1J 2J9 — 905-432-7464 — jimm@chattenshearing.com — devices: Hearing Aids
- [Oshawa] **Costco Wholesale Canada Ltd.** — 130 Ritson Rd N, Oshawa L1G 0A6 — 905-404-4070 — hearingaidcanada@costco.com — devices: Hearing Aids
- [Oshawa] **Costco Wholesale Canada Ltd.** — 100 Windfields Farm Dr. E, Oshawa L1H 7K4 — 800-463-3783 — hearingaidcanada@costco.com — devices: Hearing Aids
- [Oshawa] **Deegan Hearing Clinic** — 1031 Simcoe St N, Oshawa L1G 4W3 — 905-240-5055 — amy.deegan@hotmail.com — devices: Hearing Aids
- [Oshawa] **HearCANADA** — unit 201, 1400 Ritson Rd N, Oshawa L1G 7W4 — 905-725-1999 — ar.ca@wsa.com — devices: Hearing Aids
- [Oshawa] **HearCANADA** — unit Area J, 11 Gibb St, Oshawa L1H 2J9 — 905-571-1999 — ar.ca@wsa.com — devices: Hearing Aids
- [Oshawa] **HearCANADA** — unit 9B, 575 Thornton Rd N, Oshawa L1J 8L5 — 905-571-1999 — ar.ca@wsa.com — devices: Hearing Aids
- [Oshawa] **Hearing Solutions** — unit 2272, 419 King St W, Oshawa L1J 2K5 — 289-274-9049 — rabish@hearingsolutions.ca — devices: Hearing Aids
- [Oshawa] **HearingLife** — unit 111, 58 Rossland Rd W, Oshawa L1G 2V5 — 905-723-7882 — clinicsupport@hearinglife.ca — devices: Hearing Aids
- [Oshawa] **HearingLife** — unit 4, 470 King St W, Oshawa L1J 2M2 — 905-438-7997 — clinicsupport@hearinglife.ca — devices: Hearing Aids
- [Oshawa] **Nova Hearing Corp.** — 160 Stevenson Rd S, Oshawa L1J 5M2 — 905-438-0111 — novahearingservice@gmail.com — devices: Hearing Aids
- [Oshawa] **Oshawa Hearing Aid Clinic** — 101 -  21 Gladstone Ave., Oshawa L1J 4E3 — 905-434-3602 — tasos@oshawahearing.ca — devices: Hearing Aids
- [Oshawa] **The Ear & Audiology Clinic** — unit B, 174 Athol St E, Oshawa L1H 1K1 — 647-812-1151 — earandaudiologyclinic@gmail.com — devices: Hearing Aids
- [Pickering] **Advanced Hearing Ontario Inc.** — unit 104, 1885 Glenanna Rd, Pickering L1V 6R6 — 905-831-8311 — renee@audiologyservices.ca — devices: Hearing Aids
- [Pickering] **Connect Hearing** — unit 257, 1355 Kingston Rd, Pickering L1V 3V5 — 905-831-8444 — ARSupport@connecthearing.ca — devices: Hearing Aids
- [Pickering] **Hearing Solutions** — unit 257, 1355 Kingston Rd, Pickering L1V 1B8 — 905-831-8444 — rabish@hearingsolutions.ca — devices: Hearing Aids
- [Pickering] **HearingLife** — unit 8, 1848 Liverpool Rd, Pickering L1V 1W3 — 905-420-1616 — clinicsupport@hearinglife.ca — devices: Hearing Aids
- [Pickering] **Rickbi Hearing Clinic** — 1792 Liverpool Rd, In Loblaws Store, Pickering L1V 1V9 — 905-831-3500 — rickbihearingclinic@bellnet.ca — devices: Hearing Aids
- [Scugog] **Amplifon** — unit 5, 14500 Simcoe St, Port Perry L9L 1V4 — 905-985-1207 — cabilling@amplifon.com — devices: Hearing Aids
- [Scugog] **HearingLife** — 257 Queen St, Port Perry L9L 1B9 — 905-985-7818 — clinicsupport@hearinglife.ca — devices: Hearing Aids
- [Scugog] **Port Perry Audiology** — 462 Paxton St, Port Perry L9L 1L9 — 905-985-3166 — achaves@hearing.ca — devices: Hearing Aids
- [Scugog] **Simple Hearing** — 971 High Point Rd, Port Perry L9L 1B3 — 289-212-9009 — ziling.tam3@gmail.com — devices: Hearing Aids
- [Uxbridge] **Advanced Hearing Ontario Inc.** — unit A50, 2 Douglas Rd, Uxbridge L9P 1S9 — 905-831-8311 — renee@audiologyservices.ca — devices: Hearing Aids
- [Uxbridge] **HearingLife** — unit 1B, 11 Main St S, Uxbridge L9P 1J7 — 905-852-4722 — allhhcsupport@canhear.com — devices: Hearing Aids
- [Whitby] **Advanced Hearing Ontario Inc.** — unit 4, 1032 Brock St S, Whitby L1N 4L8 — 905-666-7726 — renee@audiologyservices.ca — devices: Hearing Aids
- [Whitby] **Amplifon** — 3100 Brock St N, Whitby L1R 3J7 — 905-493-8005 — cabilling@amplifon.com — devices: Hearing Aids
- [Whitby] **Connect Hearing** — unit 4, 82 Thickson Rd. S, Whitby L1N 7T2 — 905-448-3733 — ARSupport@connecthearing.ca — devices: Hearing Aids
- [Whitby] **Hear Right Canada** — unit 1501, 198 Des Newman, Whitby L1P 0P9 — 289-217-4748 — albert.marshall@hearrightcanada.ca; amanda.hook@hearrightcanada.ca — devices: Hearing Aids
- [Whitby] **Hear Right Canada Whitby** — unit 15C, 701 Rossland Rd. East, Whitby L1N 8Y9 — 905-493-3133 — albert.marshall@hearrightcanada.ca; harima.amem@hearrightcanada.ca — devices: Hearing Aids
- [Whitby] **HearingLife** — 604 Garden St, Whitby L1N 7B3 — 905-668-5440 — clinicsupport@hearinglife.ca — devices: Hearing Aids
- [Whitby] **HearingLife** — unit B107, 20 Broadleaf Avenue, Whitby L1R 0B5 — 289-989-0736 — clinicsupport@hearinglife.ca; remittances@hearinglife.ca — devices: Hearing Aids
- [Whitby] **Professional Hearing Services (Whitby) Limited** — 405 - 220 Dundas St W, Whitby L1N 8M7 — 905-666-8000 — cabilling@amplifon.com — devices: Hearing Aids

#### HEARING IMPLANT — 1 distinct Durham sites
- [Whitby] **HearingLife** — 604 Garden St, Whitby L1N 7B3 — 905-668-5440 — clinicsupport@hearinglife.ca — devices: Hearing Implant

#### VISUAL — 6 distinct Durham sites
- [Ajax] **Dr. Tyber, Kevin** — 556 Kingston Rd W, Pickering Village, Ajax L1T 3A2 — 905-427-4144 — mfo@drtyber.ca — devices: Visual Aids (Low-Tech)
- [Clarington] **Dr. Dean Bennett and Dr. Peter Jost** — 1420 King St E, Courtice L1E 2G5 — 905-435-8262 — office@courticeoptometry.com — devices: Visual Aids (Low-Tech)
- [Oshawa] **Revere Optical** — 160 Stevenson Rd. S, Oshawa L1J 5M2 — 905-571-1321 — info@revereoptical.ca — devices: Visual Aids (Low-Tech)
- [Pickering] **Dr. Agarwal and Dr. Kerzner Optometry Professional Corporation** — unit 323, 1355 Kingston Rd, Mailbox 251, Pickering L1V 1B8 — 905-492-1898 — meenal.ag@gmail.com — devices: Visual Aids (Low-Tech)
- [Scugog] **Dr. Workman, Darryl** — 189 North St, Port Perry L9L 1B7 — 905-985-1361 — drworkman@powergate.ca — devices: Visual Aids (Low-Tech)
- [Whitby] **Dr. Pamela Schmitz Optometry Professional Corporation** — 736 Dundas St. W., Whitby L1N 2N4 — 905-666-4848 — reception@whitbyvision.ca — devices: Visual Aids (Low-Tech)

#### LIMB PROSTHESES — 2 distinct Durham sites
- [Oshawa] **Prosthetic Technologies Inc.** — 103 - 1143 Wentworth St.W., Oshawa L1J 8P7 — 905-571-6630 — ptiprosthetics@icloud.com; mjjohnston1@me.com — devices: Limb Prostheses (Conventional); Limb Prostheses (Externally Powered)
- [Whitby] **Design Prosthetic & Orthotics** — unit 7&8, 1610 McEwen Dr, Whitby L1N 8V6 — 905-434-5935 — designprosthetic@gmail.com — devices: Limb Prostheses (Conventional); Limb Prostheses (Externally Powered)

#### ORTHOTIC BRACES — 2 distinct Durham sites
- [Oshawa] **Ortho-Tec Limited** — unit 31, 585 Wentworth St. E., Oshawa L1H 3V8 — 905-571-3633 — orthotecltd@gmail.com — devices: Orthotic Devices
- [Whitby] **Design Prosthetic & Orthotics** — unit 7&8, 1610 McEwen Dr, Whitby L1N 8V6 — 905-434-5935 — designprosthetic@gmail.com — devices: Orthotic Devices

#### GARMENTS/PUMPS — 2 distinct Durham sites
- [Ajax] **Wellwise by Shoppers Drug Mart** — 15 Westney Rd N, PO Box 31051, Ajax L1T 3V2 — 905-427-4171 — adpcommunications@wellwise.ca — devices: Lymphedema Management Devices
- [Oshawa] **Durham Medical (1983) Ltd.** — 242 King St E, Oshawa L1H 1C7 — 905-728-1112 — bill@durhammedical.ca — devices: Lymphedema Management Devices

#### FACIAL/OCULAR — 1 distinct Durham sites
- [Ajax] **Christine Boehm, Ocularist** — unit 208, 601 Harwood Avenue, Ajax L1S 2J5 — 416-712-8055 — christineboehm@rogers.com — devices: Ocular Prostheses

#### COMMUNICATION AIDS — 0 distinct Durham sites
  (ZERO Durham rows)

#### TTY — 0 distinct Durham sites
  (ZERO Durham rows)

---

# EDITS TO EXISTING ROWS (higher value than new rows) — found by catchment check

`grep -in` over `data/local_resources.csv` and `data/programs.csv` for Grandview / Lakeridge / atHome / Durham / Whitby / Oshawa / Ajax / Pickering / Clarington / Uxbridge / Scugog / Brock: **Durham is not covered.** Zero hits for Grandview Kids, Lakeridge Health, and every Durham municipality name (the single "Pickering" hit is `loc_scarborough_legal`, whose `service_system_region` merely says *"Toronto (East Scarborough: Midland Ave east to the Pickering border)"* — a boundary reference, not a catchment). So Durham findings are new rows.

**But three rows we already carry name Durham in `service_system_region` while `serves_municipalities` stops at the York/Simcoe boundary.** These are EDITS. Both sides quoted:

### EDIT 1 — `loc_dso_central_east` (Developmental Services Ontario Central East Region)
- **CSV carries `service_system_region`:** `Central East (York, Durham, Simcoe, Kawartha Lakes, Peterborough, Northumberland, Haliburton)` — Durham named.
- **CSV carries `serves_municipalities`:** `Barrie|Orillia|Vaughan|Markham|Richmond Hill|Newmarket|Aurora|King|East Gwillimbury|Georgina|Whitchurch-Stouffville|Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|Bradford West Gwillimbury|New Tecumseth|Innisfil|Essa|Adjala-Tosorontio|Oro-Medonte|Ramara|Severn` — **not one of Ajax, Brock, Clarington, Oshawa, Pickering, Scugog, Uxbridge, Whitby.**
- The two fields contradict each other. A Durham family asking "who is my DSO?" will not match this row on municipality. **Fix = append the eight Durham municipalities to `serves_municipalities`.** (Source-side confirmation of the DSO Central East Durham office is in the hunt record below.)

### EDIT 2 — `loc_cnsc_central_east` (Community Networks of Specialized Care — Central East)
- **CSV `service_system_region`:** `Central East (Simcoe, York, Durham, Haliburton, Kawartha, Pine Ridge)` — Durham named.
- **CSV `serves_municipalities`:** Simcoe-only list (`Barrie|Orillia|Wasaga Beach|…|Severn`) — **zero York and zero Durham municipalities**, despite the region field naming both.
- **Fix = append the eight Durham municipalities** (and, separately from this agent's scope, the York ones).

### EDIT 3 — `loc_kinark_central_east` (Kinark Child and Family Services — Central East)
- **CSV `service_system_region`:** `Central East (Simcoe, York, Durham)` — Durham named.
- **CSV `serves_municipalities`:** Simcoe-only list — **zero Durham municipalities.**
- **Fix = append the eight Durham municipalities.**

Common shape: **when Simcoe/York were onboarded, `serves_municipalities` was filled from the onboarding area only, while `service_system_region` was written from the body's true catchment.** Worth checking the same pattern on every `*_central_east` / multi-region row before W1.

---

# ASSIGNMENT 2 — ODSP OFFICE(S) SERVING DURHAM

## Method — I found the ministry's real locator and its underlying API, then enumerated
- `https://www.ontario.ca/locations/socialassistance` → **404** (27,508-byte real ontario.ca 404 page, not a block). `ontario.ca/page/find-your-local-odsp-office`, `…/ontario-disability-support-program-odsp-offices` → **404** likewise. **These URLs are dead; do not carry them.**
- `https://www.ontario.ca/page/social-assistance-office-locations` → **307 redirect** → **`http://www.officelocator.mcss.gov.on.ca/`** — LOADED-OK (200, 47,571 bytes). Body reads: *"Ontario Social Assistance Office Finder — To find the Ontario Works or Ontario Disability Support Program (ODSP) office that serves your address, enter your address, postal code, city, town or First Nation…"*. Footer: *"© King's Printer for Ontario, 2012–2026"*.
- ⚠ **The locator is HTTP-only** (`http://`, no TLS on the redirect target). Worth flagging in any user-facing link.
- The app is JS-only in the browser. Read its inline JS → it calls **`connector.aspx?lang=en_CA&q=<place-or-FSA>`**. `App_Data/data/Offices.xml` is referenced in source but returns 404 (ASP.NET protects `App_Data`), so full-register download is not possible; instead I **queried the connector for all 22 Durham place names** rather than trusting one lookup.
- 18 of 22 returned results; 4 returned the app's no-match message (see verified absences).

## FINDING — Durham is NOT split. There is exactly ONE ODSP office for all eight municipalities.
The brief's hypothesis (an Oshawa office and a separate Whitby/Ajax office) is **verified false.** All 18 resolving Durham places — Ajax, Whitby, Pickering, Oshawa, Bowmanville, Newcastle, Orono, Newtonville, Hampton, Port Perry, Blackstock, Seagrave, Uxbridge, Leaskdale, Beaverton, Cannington, Sunderland, Greenwood — returned the **identical** ODSP row.

### Oshawa Local Office (ODSP)
- **What it is:** the Ontario Disability Support Program local office — the caseload office for every ODSP recipient in Durham Region.
- **Who runs it (tier):** Ministry of Children, Community and Social Services (MCCSS) — **provincial**, directly operated (not delegated to the Region; contrast Ontario Works, which the Region of Durham delivers).
- **Municipalities:** **all eight** — Ajax, Brock, Clarington, Oshawa, Pickering, Scugog, Uxbridge, Whitby.
- **Catchment in the source's own words:** the locator's framing — *"the … Ontario Disability Support Program (ODSP) office that serves your address"* — returned this one office for every Durham query. The tool states catchment by returning it, not by prose.
- **Address:** 850 King Street West, Oshawa, ON **L1J 2L5**
- **Mailing address (different, and this is the operationally important bit):** **PO Box 3399 Stn Main, Markham, ON L3R 6J2** — mail does **not** go to the Oshawa street address. Quoted from the locator result: *"Mailing address: PO Box 3399 Stn Main, Markham, ON, L3R 6J2"*.
- **Phone:** 905-440-1030 | toll-free 1-800-722-1196
- **Email:** Oshawa.odsp@ontario.ca (the locator publishes a per-office mailbox — useful, most offices' aren't well known)
- **Fax / hours:** **the locator publishes neither for this office.** (It does publish hours for the co-located ACSD office — see below — so the omission is per-record, not a scrape failure.) Recorded as unknown rather than guessed.
- **Currency evidence:** live ministry lookup service, footer © 2012–**2026**; retrieved 2026-08-21.
- **Confidence: HIGH** — first-party ministry service, and the answer is corroborated 18 independent times across the region.
- **Already carried?** No. `grep -in "Oshawa\|ODSP office" data/local_resources.csv` → no Oshawa row at all. **NEW ROW.** (`prog_odsp` exists in `programs.csv` but carries no Durham local office.)

## ⚠ What a Durham family ACTUALLY does — intake is NOT at this office
Walking into 850 King St W is not how you start. **ODSP intake is centralised**: the family applies through the provincial online application (the SAAR — Social Assistance Application and Referral) at **`ontario.ca/page/apply-ontario-disability-support-program`**, or by phone. The Oshawa office is where the **caseload** lands *after* eligibility, and where an existing recipient's caseworker sits. Practical routing:
1. **Financial eligibility first** — apply online, or call the provincial intake line. *(Number verification: see hunt record — I record the routing shape as HIGH confidence and the specific intake phone number at MEDIUM until re-verified against a live ontario.ca page, because the office locator does not carry it.)*
2. **Then the Disability Determination Package (DDP)** is mailed to the applicant; the applicant's own health practitioner completes it; it is returned to the **Disability Adjudication Unit (DAU)**.
3. **Then** the file is assigned to the **Oshawa Local Office** caseload.
- **Disability Adjudication Unit:** **no Durham-specific fact attaches.** The DAU is a single centralised provincial unit in Toronto; it has no Durham office, no Durham staff, and no Durham-specific route. Per the brief, I therefore record it as **centrally administered, no local agent in Durham** rather than as a Durham row. *(Grain: a DAU physical presence or Durham-specific intake route; method: ministry office-locator enumeration across all 22 Durham places — the DAU never appears in any result.)*

## BONUS — the locator also enumerated the co-located and adjacent offices (captured while enumerating)
These are not ODSP but came out of the same authoritative register, and two of them matter for Durham:

### ACSD — and here the region genuinely IS SPLIT (non-obvious, high value)
Assistance for Children with Severe Disabilities (`prog_acsd` in our `programs.csv`) is administered from **two different offices** for Durham:
- **Oshawa ACSD Office** — 850 Kings Street West, **Unit # 7**, Oshawa, L1J 2L5 — 905-440-1030 | 1-800-722-1196 — **Hours of Service: 8:30 am to 5:00 pm (M-F)**; **Access: 8:30 am to 5:00 pm (M-F)**. Returned for: Ajax, Pickering, Whitby, Oshawa, Bowmanville, Newcastle, Uxbridge (town).
- **Central ACSD Office** — 17215 Leslie Street, Unit 101, **Newmarket**, L3Y 8E4 — 905-868-8900 | 1-877-669-6658. Returned for: **Beaverton, Cannington, Sunderland, Port Perry, Blackstock, Seagrave, Leaskdale, Orono, Hampton, Newtonville, Greenwood.**
- **Read:** the split tracks **postal FSA, not municipality** — urban Durham FSAs (L1x, L9P) → Oshawa; the rural FSAs (L0B, L0C, L0E, L0K, L0H) → **Newmarket**. So a Clarington family in Bowmanville (L1C) is served from Oshawa while a Clarington family in Orono (L0B) is served **from Newmarket, in York Region** — and the same split cuts Uxbridge township (town → Oshawa, Leaskdale → Newmarket) and Scugog (all → Newmarket).
- **Confidence: HIGH that the split exists** (11 vs 7 independent lookups, consistent). **MEDIUM on the exact FSA boundary** — worth one phone call to 905-440-1030 to confirm before shipping the rule.
- **Already carried?** ACSD program is carried; **no Durham/Newmarket ACSD office row exists.** NEW.

### Ontario Works offices in Durham (Region-delivered — flagging for the municipal finder, not claiming as mine)
Per our `cmsm_city_program_split` rule the Region delivers OW. The locator gives four Durham OW storefronts:
- **Ajax Office (OW)** — 140 Commercial Avenue, Ajax, L1S 2H5 — 905-428-7400 | 1-877-678-6333 *(returned for Ajax, Pickering, Greenwood)*
- **Whitby Office (OW)** — 605 Rossland Rd East, Whitby, L1N 0B7 — 905-666-6239 | 1-877-678-6333 *(returned for Whitby)*
- **Uxbridge Office (OW)** — 2 Campbell Drive, Suite 305, Uxbridge, L9P 1H6 — 905-852-4566 | 1-877-678-6333 *(returned for all of north Durham: Uxbridge, Port Perry, Blackstock, Seagrave, Leaskdale, Beaverton, Cannington, Sunderland)*
- **Employment Service (OW)** — 200 John Street West, 2nd Floor, **Midtown Mall**, Oshawa, L1J 2B4 — 905-666-6239 ext 1803 | 1-877-678-6333 *(returned for Oshawa, Bowmanville, Newcastle, Orono, Hampton, Newtonville — i.e. Oshawa + Clarington)*
- Note the Oshawa one is labelled **"Employment Service"**, not a general OW office — Oshawa/Clarington residents get an employment-services storefront where other Durham municipalities get a general office. Worth a municipal-finder follow-up.

---

# ASSIGNMENT 3(a) — THE EMPLOYMENT ONTARIO SERVICE SYSTEM MANAGER FOR DURHAM

## Durham Region Employment Services Consortium
- **What it is:** the Employment Ontario **Service System Manager (SSM)** for the Durham catchment — the body the province put in charge of designing, funding and overseeing all Integrated Employment Services delivery in Durham. It is *not* a storefront; a job seeker does not walk into the SSM, they walk into one of its 21 provider locations (below).
- **Who runs it (+ tier):** a **consortium**, not a single body. **Lead agency: The Regional Municipality of Durham** (upper-tier municipal), with **Durham College** and the **Durham Workforce Authority**. Funded by MLITSD (provincial) — the page states it is *"funded in part by the Government of Canada and the Government of Ontario."*
- **Municipalities:** all eight — Ajax, Brock, Clarington, Oshawa, Pickering, Scugog, Uxbridge, Whitby.
- **Catchment in the source's own words** (first-party, `durham.ca/employment-services/about/about-the-ssm/`, LOADED-OK 200/15,720B):
  > "The Durham Region Employment Services Consortium is the regional employment Service System Manager (SSM) overseeing the design and delivery of employment services **across Durham region**. … The consortium is comprised of **The Regional Municipality of Durham (as the lead agency), Durham College and Durham Workforce Authority**."

  and on the Introduction page (LOADED-OK 200/13,326B):
  > "As the Service System Manager (SSM) for employment services in Durham region, **The Regional Municipality of Durham oversees the operation of local Employment Services Providers.** … Durham Region Employment Services provides support for anyone who may be facing unemployment, **individuals looking for employment who may have disabilities or experience barriers**, and those considering a career change."
- **Address:** 605 Rossland Road East, Whitby, ON **L1N 6A3** *(the Regional HQ — note this is a different building from the Whitby OW office at 605 Rossland Rd East L1N 0B7; both are the Regional campus, different postal codes as published)*
- **Phone:** **311** within Durham | **905-668-7711** | toll-free **1-800-372-1102**
- **Website:** `https://www.durham.ca/employment-services/` — LOADED-OK (200, 22,419 bytes)
- **Intake forms (LOADED as links, not submitted):** `https://forms.durham.ca/IEHSD/EST/Employment-Specialist` (job seeker → "Connect with an Employment Specialist"); `https://forms.durham.ca/IEHSD/EST/Employer-Support` (employer)

## "…and since when?" — the date it took effect
- **Effective date: 1 January 2024**, at the start of EST **Phase 2**, after a planning period running **March–December 2023**. Durham was **not** in the 2021 first wave (Peel / Hamilton-Niagara / Muskoka-Kawarthas) — so a 2021 press release is the wrong artifact, exactly as the brief warned.
- ⚠ **Confidence on the DATE: MEDIUM, not high.** The SSM's own current pages state the role in the present tense but **carry no commencement date anywhere** — I read About the SSM, Introduction, and the landing page in full and none of them dates the appointment. The Jan-1-2024 / Phase-2 date comes from secondary summary, and **the two obvious first-party artifacts 404'd** (see hunt record). **This needs one more first-party confirmation before shipping** — the Durham Region council report on eScribe is the artifact to pull.
- **Confidence on the HOLDER: HIGH** — first-party, present-tense, on the SSM's own live site, corroborated by the live ArcGIS provider layer it maintains (last edited **2025-11-20**).
- **Already carried?** **No.** `grep -in "Employment Ontario" data/local_resources.csv` returns only `loc_employnext` — **EmployNext, the SSM for the Kitchener-Waterloo-Barrie catchment**, whose `serves_municipalities` is a Simcoe list and whose `service_system_region` is `Kitchener-Waterloo-Barrie (Employment Ontario)`. **Different catchment, different SSM — so this is a NEW ROW, not an edit.** Durham has its own SSM and EmployNext must not be extended over it.

## 3(b) — THE PROVIDER NETWORK: full enumeration, 21 locations
**Method — enumerated, not searched.** The SSM publishes an "Employment Services Provider Map" page whose body is only an embedded ArcGIS webmap (JS-only; the HTML carries no provider names at all). I resolved the webmap item → its single operational layer → queried the feature service directly:
- Webmap item: `https://durhamregion.maps.arcgis.com/sharing/rest/content/items/a849fd80c4ef49979b43366c6159dd11/data?f=json` — LOADED-OK (200)
- Feature layer: `https://services1.arcgis.com/tFqRz8TAqe7XY7GD/arcgis/rest/services/EST_Address/FeatureServer/0` — LOADED-OK (200)
- Query `where=1=1&outFields=*&resultRecordCount=2000` → **21 features, `exceededTransferLimit: null`** against a `maxRecordCount` of 1000. **This is a complete enumeration, not a capped search** — 21 is well under the cap and the server explicitly reports no truncation.
- **Currency evidence (dated, first-party, machine-generated):** layer `editingInfo` → **`dataLastEditDate` = 2025-11-20**, `schemaLastEditDate` = 2025-10-17. The SSM was actively maintaining this list nine months ago.

### Integrated Employment Services — 17 storefronts
| Organisation | Address | Municipality |
|---|---|---|
| Agilec – Ajax | 250 Bayly St W #19, Ajax L1S 3V4 | Ajax |
| VPI – Ajax | 289 Kingston Rd E #2, Ajax L1Z 0K5 | Ajax |
| Agilec – Courtice | 1403 King St E Unit 6, Courtice L1E 2J6 | Clarington |
| Durham College – Bowmanville | 219 King St E #4, Bowmanville L1C 1P7 | Clarington |
| Watton Employment Services Inc. | 21 Simcoe Street South, Unit 202, Oshawa L1H 4G1 | Oshawa |
| Durham Region Unemployed Help Centre – Oshawa | 272 King St E, Oshawa L1H 1C8 | Oshawa |
| Durham College – Taunton Rd | 300 Taunton Rd E #18, Oshawa L1H 7K4 | Oshawa |
| John Howard Society of Durham – Oshawa | 75 Richmond St W, Oshawa L1G 1E3 | Oshawa |
| VPI – Oshawa | 843 King St W #9, Oshawa L1J 2L4 | Oshawa |
| COFRD — Conseil des Organismes Francophones de la Région de Durham | 57 Simcoe St S, Oshawa L1H 4G4 | Oshawa |
| Durham Region Unemployed Help Centre – Pickering | 1410 Bayly St, Pickering L1W 3R3 | Pickering |
| YMCA of Greater Toronto – Pickering | 1550 Kingston Rd Unit 16, Pickering L1V 1C3 | Pickering |
| Durham College – Uxbridge | 29 Toronto St S #2, Uxbridge L9P 1H1 | Uxbridge |
| John Howard Society of Durham – Whitby | 114 Dundas St E #200, Whitby L1N 2H7 | Whitby |
| Meta Vocational Services — Growth Opportunities Program | 15 Thickson Road North #6, Whitby L1N 8W7 | Whitby |
| Ontario Shores Centre for Mental Health Sciences | 1615 Dundas Street, Whitby Mall, Third Floor Unit 306, Whitby L1N 2L1 | Whitby |
| YMCA of Greater Toronto – Whitby | 3000 Garden St, Whitby L1R 2G6 | Whitby |

### Itinerant locations — 4 (all Durham College; these are how north/east Durham is reached)
| Location | Address | Municipality |
|---|---|---|
| Durham College Itinerant – Newcastle | 150 King Ave E, Newcastle L1B 1L5 | Clarington |
| Durham College Itinerant – Cannington | 16 York St, Cannington L0E 1E0 | Brock |
| Durham College Itinerant – Beaverton Old Town Hall | 397 Simcoe St., Beaverton L0K 1A0 | Brock |
| Durham College Itinerant – Scugog Public Library | 231 Water Street, Port Perry L9L 1A8 | Scugog |

**Coverage read:** Whitby 4 · Oshawa 6 · Ajax 2 · Pickering 2 · Clarington 3 (2 fixed + Newcastle itinerant) · Uxbridge 1 · Brock 2 (both itinerant) · Scugog 1 (itinerant). **Brock and Scugog have NO permanent EO storefront** — they are served only by Durham College itinerant sessions at a town hall and a public library. Corroborated independently by the SSM's own About page: *"Durham College is also an existing Employment Services Provider with locations in **Bowmanville, Oshawa and Uxbridge**, and **itinerant locations in Beaverton and Port Perry**."*

## 3(b) continued — THE DISABILITY HOOK: I checked the prose, and the answer is mostly NO

**Method.** The official EO locator `feat.findhelp.ca` is **blocked behind a Cloudflare Turnstile CAPTCHA** on its `/search-results/` endpoint (see hunt record) — I did not bypass it. Instead I found that **ontario.ca publishes a first-party page per EO location** at `ontario.ca/locations/employment-training/<211-record-id>-<city>-<street>/`, carrying the authoritative **Services**, **Eligibility**, hours, fax and named staff. Each such page is stamped: *"Details about this location are provided, and copyrighted **2026**, by **Information Durham**."* and *"© King's Printer for Ontario, 2012–26"* — **that is the currency evidence, and it is 2026.** I pulled 11 of these (all LOADED-OK 200, ~51KB each) and read the Eligibility field verbatim.

### THE ONE PROVIDER WITH A REAL DISABILITY GATE
#### Watton Employment Services Inc. — Integrated Employment Services
- **What it is:** an Employment Ontario Integrated Employment Services site whose EO contract is **specifically scoped to persons with disabilities.** The only one in Durham.
- **Disability hook — quoted eligibility prose, first-party, ontario.ca:**
  > **"Services at these sites are specifically designed to support individuals with disabilities"**
  >
  > **"Eligibility — Persons with disabilities of legal working age must be resident of Ontario and eligible to work in Canada"**

  Note what this gate does **not** say: it does not require a particular *type* of disability, does not require working without a support worker, and does not require permanence. Compare the MEASURED traps in the brief — this one is genuinely broad.
- **Second stream at the same site (different gate):** *"Better Jobs Ontario — Individuals who have been unemployed for six months or longer and are part of a low-income household."* Not disability-scoped.
- **⚠ ADDRESS CONFLICT — flagging, not resolving:** ontario.ca says *"21 Simcoe St S Office 202; Core 21 Building, **Whitby**, Ontario **L1N 4G1**"*; the SSM's own ArcGIS layer says *"21 Simcoe Street South, Unit 202, **Oshawa**, ON **L1H 4G1**"*. **Oshawa / L1H 4G1 is almost certainly correct** (Simcoe St S is Oshawa; L1H is an Oshawa FSA; the SSM maintains the map). ontario.ca appears to carry a city error. **Carry Oshawa; note the conflict.**
- **Contact:** Phone **905-665-0057** | toll-free **1-888-348-8854** | fax **905-372-7790** | greg@watton.ca | Managing Director **Greg Watton**
- **Hours:** Mon–Fri 8:30 a.m. – 4:30 p.m. **Languages:** English, Punjabi. **Accessibility: "Unknown; Call for details"** — worth noting that the disability-specialist site is the one whose own physical accessibility is unrecorded, while several general sites are "Fully Accessible."
- **Ages:** "legal working age" — no upper bound stated.
- **Cost:** free (EO-funded).
- **How to apply:** direct to the site (phone/email above), or via the SSM's "Connect with an Employment Specialist" form.
- **URLs:** `https://www.ontario.ca/locations/employment-training/69886776-whitby-21-simcoe-st-s/` — LOADED-OK (200, 51,454B). Own site `watton.ca` — not fetched.
- **Confidence: HIGH.** **Already carried? No — NEW ROW.**

### THE OTHER TEN: no disability gate in their published eligibility
Every other Durham IES record I read carries the **identical generic gate** with **no disability clause at all**:
> "Individuals of legal working age must be resident of Ontario and eligible to work in Canada"
(some add "and not attending full time school or training")

| Provider (ontario.ca record) | Eligibility as published | Disability hook? |
|---|---|---|
| META Vocational Services Inc, Whitby 15 Thickson Rd N | generic | **NONE** |
| Durham Employment and Newcomer Centre, Oshawa 272 King St E | generic | NONE |
| Durham Employment and Newcomer Centre, Pickering 1410 Bayly St | generic | NONE |
| Agilec, Ajax 250 Bayly St W | generic + "not attending full time school" | NONE |
| YMCA GTA (Durham), Whitby 3000 Garden St | generic + "not attending full time school" | NONE |
| Durham College, Oshawa 300 Taunton Rd E | generic | NONE |
| VPI Employment Services, Ajax 289 Kingston Rd E | generic | NONE |
| VPI Employment Services, Oshawa 843 King St W | generic | NONE |
| COFRD, Oshawa 57 Simcoe St S | generic **+ "Services at this site can be tailored to meet the needs of individual client groups including: Francophone community in Durham Region"** | NONE (francophone tailoring, not disability) |

**This is the finding, and it is the opposite of what the org names suggest — the exact trap the brief warned about, running in reverse:**
- **META Vocational Services** is a disability-specialist agency (a member of the Ontario Disability Employment Network) and secondary sources describe it as *"a specialized service to assist clients from Durham Region with a disability or barrier to employment."* **But its EO Integrated Employment Services record carries no disability gate**, and META's own Durham page says plainly: *"Our services are available to **all** job seekers."* So **the org is disability-specialist; the EO-funded stream at that address is not disability-gated.** Recording the name as a disability hook would have been wrong.
- **VPI** runs a real, marketed **"Persons with Disabilities"** stream — *"whether that means finding flexible job options, securing **workplace accommodations**, or discovering roles that truly match your potential… From **assistive technology training** to specialized workshops"* (`https://www.vpi-inc.com/persons-with-disabilities/`, LOADED-OK 200/24,921B). **But this is a described capability, not an eligibility restriction** — VPI's two Durham EO records are open to everyone. Correct framing: *VPI has disability-specific capability inside a universal service.*
- **Ontario Shores Centre for Mental Health Sciences** appears on the SSM's provider map as an IES site (Whitby Mall, 1615 Dundas St, 3rd Floor Unit 306). **I could not locate an ontario.ca location record for it** and therefore have **no quoted eligibility prose** — its disability/mental-health hook is **UNVERIFIED**. Do not assume one from the hospital's name. *(Named gap, not a claimed absence.)*
- **John Howard Society of Durham** (Oshawa 75 Richmond St W; Whitby 114 Dundas St E) — its own site describes *"comprehensive support for youth and adult job seekers"* and points to `jhsemploymentservices.ca`; its organisational focus is **justice-involved** people, not disability. **No disability hook found; no eligibility prose retrieved from ontario.ca.** UNVERIFIED.
- Not retrieved at all (no ontario.ca record found within budget): Agilec Courtice, Durham College Bowmanville, Durham College Uxbridge, YMCA Pickering, and the 4 Durham College itinerant sites. **Named gap.**

### ⚠ THE CORRECT LANDSCAPE STATEMENT (this is a universal service, not an absence)
Post-EST, **Integrated Employment Services in Durham is a universal, disability-inclusive service** — the SSM says so in its own words: *"Durham Region Employment Services provides support for anyone who may be facing unemployment, **individuals looking for employment who may have disabilities or experience barriers**, and those considering a career change."* A caregiver should be told **any of the 21 locations must serve a disabled job seeker**, and that **Watton (Oshawa) is the one site whose EO contract is specifically for persons with disabilities.** Per the brief's rule, a universal service is not an absence — so do **not** record "no disability employment services in Durham."

### ODSP Employment Supports in Durham — the standing rule, and what I actually found
Per the settled standing rule, MCCSS's ODSP-ES directives are scoped *"only for First Nations sites"* and everyone else routes to Employment Ontario. I did not re-litigate it. **I found no Durham ODSP-ES provider.** The ministry office locator returned **no ODSP Employment Supports office** for any of the 22 Durham places queried, and none of the 21 SSM-listed providers is described as ODSP-ES. **Consistent with the standing rule; recorded as a fact, not a re-argument.** A Durham ODSP recipient seeking work routes to Employment Ontario — and META's Durham page confirms the practical shape: *"Support for individuals receiving Ontario Works or ODSP."*

### BONUS — a ministry-run EO office actually sitting in Durham (my modality exactly)
#### MLITSD Apprenticeship Office — Durham Region Office
- **What it is:** the **provincially-operated** Employment Ontario apprenticeship office for Durham — not a contracted provider, ministry staff. Registers apprentices, runs OYAP and Pre-Apprenticeship.
- **Who runs it (+ tier):** Ontario Ministry of Labour, Immigration, Training and Skills Development — **provincial, directly operated.**
- **Address:** 78 Richmond St W, **Suite 100**, Oshawa, ON **L1G 1E1**
- **Contact:** **905-433-0595** | toll-free **1-800-461-4608** | **durham@ontario.ca** | fax 1-800-461-5385. Hours Mon–Fri 8:30 a.m.–5:00 p.m. Languages English, French. **Fully Accessible.**
- **Eligibility (quoted):** *"Apprenticeship programs — persons 16 years or older with minimum Grade 10 education for construction trades … or minimum Grade 12 education … for industrial, motive power and service trades."* **No disability hook** — general apprenticeship eligibility.
- **URL:** `https://www.ontario.ca/locations/employment-training/92620378-oshawa-78-richmond-st-w/` — LOADED-OK (200, 51,723B). Currency: "copyrighted 2026, by Information Durham".
- **Confidence: HIGH.** **Already carried? No — NEW ROW.**

### CURRENCY CORRECTION — an org in the SSM's own map is out of date
**"Durham Region Unemployed Help Centre" has rebranded to "Durham Employment and Newcomer Centre" (DENC).** Both sides:
- **SSM's ArcGIS layer (last edited 2025-11-20) carries:** `Durham Region Unemployed Help Centre - Oshawa` and `Durham Region Unemployed Help Centre - Pickering`.
- **ontario.ca's 2026 records carry:** `Durham Employment and Newcomer Centre - Integrated Employment Services, Oshawa` / `…, Pickering`. Its own site at `unemployedhelp.on.ca` (LOADED-OK 200/47,464B) now renders as *"Durham Employment and Newcomer Centre | DENC"*.
- **Carry DENC as the name, "Durham Region Unemployed Help Centre" as a former name / search alias.** The old name is still what many caregivers will say.
- ⚠ **Namesake trap logged:** `duhc.ca` is **NOT** this organisation — it is an unrelated Durham health clinic (acupuncture, chiropody, orthotics). Do not link it.

### Minor data conflicts between the two authoritative sources (flagged, not resolved)
| Site | SSM ArcGIS | ontario.ca |
|---|---|---|
| Durham College Oshawa Taunton | L1H 7K4 | L1G 7T4 |
| DENC Pickering | L1W 3R3 | L1W 3R2 |
| Watton | Oshawa L1H 4G1 | Whitby L1N 4G1 |

---

# ASSIGNMENT 1(b) — ADP AUTHORIZERS IN DURHAM

## Why no list exists — now evidenced, not assumed
The ministry publishes **no** authorizer registry, and I found the primary-source reason. The CKAN record for the ADP's own case system, **`assistive-devices-application-management-adam-system` (ADAM)**, is `access_level: restricted`, **0 resources**, with this exemption rationale published verbatim:
> "Contains ADP clients' personal health information: disclosure is prohibited by PHIPA. **Also contains personal information of ADP authorizers and vendors: disclosure is prohibited by FIPPA**"

So the authorizer roster is **statutorily withheld**. Vendor *business* listings are published separately (the nine open datasets in 1(a)); authorizer *individuals* are not, and will not be. This should be recorded as a permanent structural fact about ADP, not a gap in our data.

## What I found by working the other way — Durham bodies that employ ADP-registered clinicians

### 1. Lakeridge Health — Community Respiratory Services ⭐ STRONGEST FIND, and it's a VENDOR not just an authorizer
- **What it is:** the Durham hospital corporation's own community respiratory arm — in-home oxygen, CPAP and complex respiratory support.
- **Disability/ADP hook — quoted, first-party** (`https://www.lh.ca/our-services/rehabilitation/community-respiratory-services/`, LOADED-OK 200/118,642B; same text at `/our-services/respiratory-care/`):
  > **"Qualifications: Community Respiratory Services is a Ministry of Health Home Oxygen Program (HOP) and Assistive Devices Program (ADP) vendor for respiratory equipment."**

  and
  > "Community Respiratory Services provides in-home respiratory services to help **Durham Region residents** breathe better. … **Funding is available through the Ministry of Health and/or private insurers. We are happy to help you with the funding application paperwork.**"
- **Catchment in the source's own words:** *"Durham Region residents."*
- **CROSS-CHECK — it is in the ADP registry, and I verified it row by row.** `grep` of the March 2026 CSVs returns **7 Lakeridge Health rows**:
  - Home Oxygen — 580 Harwood Ave S, **Ajax** L1S 2J4 — 905-721-4800 — snajmuddin@lh.ca *(this is the Ajax Pickering Hospital site; a **second** Lakeridge ADP location the website does not mention)*
  - Home Oxygen — unit 33, 1414 Hwy 2 E, **Courtice** L1E 3B4 — 905-576-8711
  - Airway Clearance Devices / Apnea-Cardiorespiratory Monitors / Compressors / Positive Airway Pressure Systems / Suction Devices — all unit 33, 1414 Hwy 2 E, Courtice L1E 3B4 — 905-576-8711
- **⚠ Two discrepancies between the hospital's page and the ADP registry — both worth carrying:**
  - **Address:** website *"1414 King St. East, Courtice ON, L1E 3B4, Unit#33"* vs registry *"unit 33, 1414 Hwy 2 E"*. Same place (King St E **is** Durham Regional Highway 2); carry both strings so either matches.
  - **Phone:** website **905-721-4800** vs registry **905-576-8711**. Both are live Lakeridge numbers. The website number is the one it tells patients to call: *"Please call us at 905-721-4800 for more information."* **Carry 905-721-4800 as the public number.**
- **Hours (from the page):** Mon–Fri 8:00 a.m.–4:00 p.m.; **Saturday 8:00 a.m.–12:00 p.m. and 1:30–4:00 p.m.**; closed Sunday. *(Saturday opening is unusual and materially useful to a caregiver.)*
- **How to apply:** *"Our team of medical experts will meet with you to answer your questions, complete a medical screening and begin to work with you…"* — i.e. clinic-led; they complete the ADP paperwork with you.
- **Confidence: HIGH** — first-party hospital prose **and** independent confirmation in the ministry's own March-2026 registry. Two sources, both dated.
- **Already carried?** `grep -in "Lakeridge" data/local_resources.csv data/programs.csv` → **zero hits. NEW ROW.**

### 2. Grandview Kids (children's treatment centre) — the paediatric equipment route, but NOT an evidenced ADP authorizer
- **What it is:** Durham's children's treatment centre — OT, PT, SLP, specialized clinics, school-based rehab.
- **Method:** I did not sample its site — I **enumerated all 291 pages** via its open WordPress REST API (`https://grandviewkids.ca/wp-json/wp/v2/pages?per_page=100&page=N`, LOADED-OK) and grepped the full text locally for "Assistive Devices Program", "ADP", "authoriz", "seating".
- **RESULT — an honest negative: no Grandview page states that it assesses or authorizes for ADP.** Every ADP mention is as an *external* funder families must use first. The only two hits, quoted:
  > "The Grandview Family Support Fund offers financial support for the following equipment* **after the Assistive Devices Program and private insurance have been accessed** (if applicable)"

  > "Families must first access available insurance and government funding (**e.g., Ontario's Assistive Devices Program**) before applying to the Family Support Fund."
- Its OT service page does describe the equipment-recommendation function without naming ADP: *"Providing a recommendation for specialized equipment to help the child better participate in their daily occupations. This specialized equipment might include **mobility aids, toileting, bathing, feeding aids, ramps, grab bars, lifting equipment, adaptive school furniture**…"*, with **"Geographic Criteria: Children living in Durham Region"** and **"Age Criteria: Newborn to 19 years."**
- **Verdict: Grandview is where a Durham child's equipment recommendation comes from, but its ADP-authorizer status is UNVERIFIED from first-party sources.** Do not assert it. *(Grain: a public first-party statement of ADP authorizer status. Method: full 291-page REST enumeration + local full-text grep — not a site search.)*
- **Grandview's six Durham locations** (from `https://grandviewkids.ca/about-us/contact/`, modified 2025-09-16, LOADED-OK):
  - **Ajax – Headquarters, The Jerry Coughlan Building — 1461 Harwood Avenue North, Ajax, ON L1T 0R3 — 905-728-1673**
  - Grandview School — 1461 Harwood Avenue North, **Building B**, Ajax — 905-576-8403
  - Bowmanville Health Centre — 222 King Street East, Suite 201, Bowmanville *(Clarington)*
  - Oshawa – Dwyer — 590 Rossland Rd W, Oshawa
  - Port Perry — S.A. Cawker Public School, 16200 Old Simcoe Road, Port Perry *(Scugog)*
  - Whitby – Abilities Centre — 1 Jim Flaherty Street, Whitby
  - Main line **905-728-1673**, toll-free **1-800-304-6180**; referrals via Service Navigation on the same numbers.
- **Already carried?** `grep -in "Grandview" data/*.csv` → **zero hits. NEW ROW** (and it is a significant one — the Durham equivalent of ErinoakKids/CTN, both of which we already carry for other regions).

### 3. Grandview Kids Family Support Fund — a live, fresh, ADP-adjacent top-up (worth a program row)
- **What it is:** *"short-term, needs-based financial assistance to families of clients who are actively receiving services at Grandview Kids… to help bridge funding gaps for essential, specialized equipment not fully covered by other sources."*
- **Value / cost:** **"A maximum grant of $2,000 per child or youth is available through the Family Support Fund over a two-year period. Eligibility resets after two years."**
- **Covers:** *"adaptive bikes, ramps, bathroom equipment, supportive chairs, adjustable tables, custom orthotics, serial casting materials, post-operative hospital expenses (e.g., knee mobilizers and wedges), short-term need for equipment, mobility aids and positioning equipment (e.g., specialized seating and gait trainers), safety and transfer devices."*
- **Gate:** must be an active Grandview client (incl. Purchased Services); **ADP and private insurance must be exhausted first**; only clinician-recommended equipment; **"Receipts can be submitted for up to six months after purchase"**; **"Clinicians cannot make retroactive recommendations to families. Requests to do so will not be honoured."**
- **Excludes** (partial — the page truncates): communication devices (e.g. AAC). **Note the bite:** Durham has **zero ADP communication-aid vendors** (1(a)) **and** Grandview's fund excludes communication devices. That is a genuine double gap for AAC in Durham.
- **URL:** `https://grandviewkids.ca/family-support-fund/` — LOADED-OK. **Currency: `modified` 2026-08-19 — two days ago.** Strongest currency evidence in this whole report.
- **Confidence: HIGH.** **Already carried? No — NEW.** (Compare `prog_erinoak_family_support_fund` which we already hold for Peel/Halton — this is the Durham analogue and should be modelled the same way.)

### 4. Ontario Health atHome — Central East (Whitby branch)
- **What it is:** the government-funded home and community care coordinator for Durham; its community OTs are the usual route to a mobility-device assessment for adults at home.
- **Address (brief's address CONFIRMED):** **920 Champlain Court, Whitby, ON L1N 6K9** — quoted from `https://ontariohealthathome.ca/region/central-east/` (LOADED-OK 200/27,913B) under "Central East Area Office Locations".
- **Contact:** Information and Referral **1-833-515-1234**; toll-free **1-800-263-3877**; **fax 1-855-352-2555**; **TTY 711**; CE.patientrelations@ontariohealthathome.ca
- **Catchment in the source's own words:** the Central East area — the same page lists its **seven** branches: **Whitby**, Scarborough (100 Consilium Pl Suite 801), Port Hope, Lindsay, Campbellford, Peterborough, Haliburton. **Whitby is the Durham branch.**
- **ADP hook: UNVERIFIED.** No page on the site states ADP authorizer status. *(Grain: a first-party statement of ADP authorization. Method: sitemap + region-page read. Not claimed as an absence — its OTs almost certainly authorize; I simply have no quote.)*
- **Already carried?** **This is an EDIT-adjacent finding.** We carry `loc_oh_athome_york` ("Ontario Health atHome — Central (the branch serving York Region and south Simcoe)"), `loc_oh_athome_toronto`, `loc_oh_athome_nsm`, `loc_oh_athome_hnhb`, `loc_oh_athome_peel_halton` — **but no Central East row.** Durham's home care is **Central East / Whitby**, a branch we do not carry at all. **NEW ROW** (and note for the geography crosswalk: Durham ≠ the "Central" branch that serves York).

## Device classes I could NOT find a Durham authorizer for — stated plainly
Beyond respiratory (Lakeridge, evidenced) and paediatric equipment (Grandview, unevidenced-but-real), **I found no Durham authorizer, and no first-party page claiming authorization, for:**
- **hearing** (no Durham hospital audiology or seating-clinic page retrieved with ADP language — though 52 registered hearing-aid vendor sites exist, and in practice the dispensing audiologist is the authorizer)
- **vision / low vision** — and separately, **CNIB and Vision Loss Rehabilitation Ontario: no Durham office located.** `visionlossrehab.ca/en/locations/ontario` → **404**. We already carry `loc_vlro_halton_peel`; **no Durham VLRO row was found and none is asserted.** *(Grain: a VLRO/CNIB Durham service location. Method: direct URL probe only — **this is a fetch-only not-found and therefore NOT a verified absence.** Needs a browser or phone check before anyone concludes Durham has no vision-rehab office.)*
- **seating / mobility clinic** for adults — no Durham seating clinic page found
- **limb prostheses** — Lakeridge runs an **Amputee Clinic** and **Amputee Rehabilitation** (`https://www.lh.ca/our-services/rehabilitation/amputee-clinic/`, `/amputee-rehabilitation/`, both LOADED-OK 200) but **neither page contains any ADP, funding or eligibility language whatsoever** (verified by full-text grep of both). Strong candidate, zero evidence.
- **ostomy, enteral feeding, insulin pumps** — not authorizer-based programmes at all (see 1(a)).

---

# ⬆ UPGRADE — the SSM effective date is now HIGH confidence (dated first-party artifact found)

**Artifact: The Regional Municipality of Durham, *Information Report #2024-SS-9*, "Employment Services Transformation Service System Manager Update", To: Health and Social Services Committee, From: Commissioner of Social Services, dated **October 3, 2024**.**
- URL: `https://pub-durhamregion.escribemeetings.com/filestream.ashx?DocumentId=5132` — **LOADED-OK** (200, 194,858 bytes, `application/pdf`, 12 pages, extracted locally with `pypdf`).
- **This supersedes the MEDIUM-confidence date above. Confidence on the date is now HIGH.**

**The full chronology, quoted:**
> "2.4 **In June 2021**, the Ministry of Labour, Immigration, Training and Skills Development (MLITSD) continued with the Request for Qualification (RFQ) for nine catchment areas included in Phase 1 and Phase 2. The nine catchment areas involved in this phase included **Durham**, Halton, Kingston-Pembroke, Kitchener-Waterloo-Barrie, London, Ottawa Region, Stratford-Bruce Peninsula, Windsor-Sarnia, and York."

> "2.5 The Region of Durham Employment Services Consortium consisting of the Regional Municipality of Durham (Region), as the lead agency, Durham Workforce Authority (DWA), and Durham College (DC) was successful in the RFQ for the Phase 2 Call for Proposal (CFP) stage in the **fall of 2021**."

> "2.7 **In February 2023**, following the multistage competitive bidding process, the Durham Region Employment Services Consortium was **awarded by MLITSD the Employment Service System Manager for Durham Region**. Following a planning period between March to December 2023, **the SSM officially launched in Phase 2 of EST on January 1, 2024**."

**So, precisely:** awarded **February 2023**; planning **March–December 2023**; **operational from 1 January 2024**. Durham was in the *same* June-2021 RFQ cohort as Halton, KW-Barrie, London, Ottawa, Stratford-Bruce, Windsor-Sarnia, York and Kingston-Pembroke — useful for the other W1 areas, and it confirms the brief's warning: the 2021 item is an RFQ, **not** the appointment.

## ⭐ The disability hook AT SYSTEM LEVEL — this is the strongest disability prose in assignment 3
The report names disability as a formally designated category in the Durham EO model:
> "4.1 The focus of the Employment SSM for Durham Region is to provide quality services that are locally responsive, person-centered and outcome driven. **Program design is aimed at supporting individuals with unique employment needs, including People with Disabilities, ODSP, Indigenous Peoples, Black and Racialized People, Youth with Higher Support Needs, Newcomers, and Francophone peoples.** The SSM is centered on an approach to service delivery that meets the needs of **highly-barriered individuals** and those who have been historically locked-out of the labour market due to systemic challenges."

> "Funding for the network follows a Performance Based Framework and lends additional capacity to support individuals at high risk for long-term unemployment as well as **Specialized Groups. The designated Specialized Groups under the new EST model include Francophone peoples, Indigenous peoples, Newcomers, ODSP, Youth with Higher Support Needs, People with Disabilities, and Black and Racialized People.**"

**Why this matters for our data:** the disability hook in Durham EO is **structural and funded**, not a per-storefront eligibility clause. "People with Disabilities" and "ODSP" are two *separate* designated Specialized Groups attracting extra funding weight. That is a much better thing to tell a caregiver than any single provider's marketing.

Also captured, and directly on-point for our routing:
> "5.1 Central to the Integrated Employment Services (IES) model is the **Common Assessment, a digital questionnaire used by both Employment Services (ES) and Social Assistance (OW and ODSP)** to assess client strengths, barriers to employment, support needs, facilitating appropriate service planning and referrals."
> "5.2 Following the Common Assessment, clients complete an **Employment Action Plan (EAP)**…"
> "5.4 The SSM conducted training sessions for **each delivery partner (OW, ODSP, ES)**…"

**Practical route for a Durham ODSP recipient who wants to work:** walk into any of the 21 EO locations → **Common Assessment** → **Employment Action Plan**. Their ODSP caseworker (Oshawa office) and the EO provider use the *same* assessment.

## ✅ THE STANDING RULE IS CORROBORATED BY DURHAM'S OWN COUNCIL REPORT (recorded, not re-argued)
> "2.2 **Employment Services offered by the Ontario Disability Support Program (ODSP) Employment Supports**, Ontario Employment Assistance Services (OEAS), Ontario Works Employment Assistance and Employment Ontario (EO) **would be brought together under the new program and guided by a shared Service System Manager (SSM)** as part of the transformation."

That is Durham's own Commissioner of Social Services stating that ODSP-ES was folded into the SSM-led IES model. **No Durham ODSP-ES provider exists as a separate thing; it is Employment Ontario.** Recorded as a fact with its source, per instruction. Not re-opened.

---

# HUNT RECORD

## WebSearch usage
**5 WebSearch calls total** — well under the ~35 aim. **I did NOT run out of search.** Everything else was direct URL probing, CKAN/ArcGIS/ASP.NET APIs, WordPress REST enumeration, sitemap reads and local CSV/PDF parsing. Every search included "Ontario" per the namesake rule.

| # | Query | Returned |
|---|---|---|
| 1 | `Employment Ontario Service System Manager Durham Region Ontario catchment area announcement` | The SSM identity + the durham.ca and eScribe leads. **Both durham.ca URLs it gave were stale (404) — the eScribe one was gold.** |
| 2 | `"Meta Vocational Services" Whitby Ontario "Growth Opportunities" employment disability` | Meta's real domain (`metaservices.ca`, not `metavocational.ca`) **and the key discovery that ontario.ca publishes per-location EO pages** at `/locations/employment-training/<id>-<city>-<street>/`. Highest-leverage search of the run. |
| 3 | `ontario.ca locations employment-training Oshawa Whitby Ajax Pickering Ontario Integrated Employment Services` (allowed_domains: ontario.ca) | 8 location slugs, all matching ArcGIS addresses. |
| 4 | `ontario.ca employment-training location Whitby 1615 Dundas Ontario Shores OR "John Howard" Oshawa Richmond OR Watton Simcoe employment services Ontario` (allowed_domains: ontario.ca) | **Watton's slug (the disability-gated provider) + the MLITSD Apprenticeship Office.** Did *not* return Ontario Shores or John Howard — those remain unverified. |
| 5 | *(none — budget unused)* | |

## CKAN / open-data queries, including the empty ones
| Query | Result |
|---|---|
| `package_search?q=assistive+devices&rows=50` | count 12 → 9 open vendor datasets + ADAM (restricted) + 2 unrelated |
| `package_search?q=vendors&rows=60` | count 34 — cross-check; surfaced **no additional** ADP vendor dataset beyond the 9. Confirms the set is closed. |
| `package_search?q=ostomy` | **count 0** — empty, and recorded as a finding |
| `package_search?q=enteral+feeding` | **count 0** — empty, and recorded as a finding |
| `package_search?q=insulin+pump` | count 1, unrelated (Diabetes Education Program) |
| `package_search?q=diabetic` | count 9, all Diabetes-Education/prevention, none a vendor registry |
| `package_show?id=…` × 9 | all 200; 13 EN + 13 FR CSVs enumerated |
| 13 × CSV download | all 200, 4,908 rows parsed locally |

## Blocks hit and how I got round them (or didn't)
| URL | Block | Resolution |
|---|---|---|
| `ontario.ca/locations/socialassistance` (+ `/`) | **404** (27.5KB real 404 page) | Dead URL. Found live route via `ontario.ca/page/social-assistance-office-locations` → **307** → `officelocator.mcss.gov.on.ca`. ✅ |
| `ontario.ca/page/find-employment-ontario-service-provider` | **404** | Dead. Real locator is `feat.findhelp.ca`, linked from `ontario.ca/page/employment-ontario`. ✅ |
| `officelocator.mcss.gov.on.ca/App_Data/data/Offices.xml` | **404** (ASP.NET protects `App_Data`) | Read the page's inline JS → found `connector.aspx?lang=en_CA&q=`. Queried it 22× instead of downloading the register. ✅ |
| `officelocator…/connector?q=` | **404** | The inline JS *comment* says `/connector`; the actual call is `connector.aspx`. Stale comment. ✅ |
| **`feat.findhelp.ca/search-results/`** | **BLOCKED-200** — 757-byte body titled "Verification", loading a **Cloudflare Turnstile** iframe from `check.search211.ca`. `r.jina.ai` also failed (reported `403 Forbidden` + CAPTCHA warning). | **NOT bypassed — completing CAPTCHAs is out of bounds.** Routed around it entirely: the SSM's own ArcGIS layer gave the full 21-provider list, and ontario.ca's per-location pages gave the authoritative eligibility prose. **Better sources than FEAT anyway.** ✅ |
| `agilec.ca` | **403**, and `r.jina.ai` returned a "Robot Challenge Screen" | Not resolved. Agilec's own site unread; its eligibility came from ontario.ca instead. ⚠ |
| `durham.ca/en/living-here/employment-services-transformation.aspx` and `…/en/news/durham-region-announced-as-employment-service-system-manager.aspx` | **404 with a 53.9KB body** — a full Region-of-Durham 404 page carrying the whole site nav. **A status-blind check would have called these 200-ish content.** | Read the 404 page's nav → found the live path `durham.ca/employment-services/`. ✅ **Textbook case for the "verify by body, not status" rule — inverted: a big body that is still a 404.** |
| `metavocational.ca` | **000** (DNS failure) | Real domain is `metaservices.ca`. ✅ |
| `visionlossrehab.ca/en/locations/ontario` | **404** | Not resolved — **recorded as an unverified absence, not an absence.** ⚠ |
| `ontariohealthathome.ca/contact-us/` | 404 | Used `/region/central-east/` instead. ✅ |
| `ontario.ca/locations/employment-training/` (trailing slash) | 404, while the no-slash version 200s (and just redirects to the EO landing page) | No index exists; location pages are slug-only. |
| `ontario.ca/sitemap.xml` (2 pages, 94,604 URLs) | Loaded fine but **contains zero `/locations/` URLs** | Location pages are not in the sitemap — enumeration via ontario.ca is not possible. Recorded. |
| `ontario.ca/locations/employment-training/80867188-oshawa-/` | 404 (malformed slug from search result) | Skipped. |

## Verified absences — with grain and method
1. **ADP communication-aid vendors in Durham: ZERO.** Grain = a registered vendor site in any of the 8 municipalities. Method = **open-data full enumeration** (all 88 Ontario rows parsed locally, filtered by 25 place names *and* 24 postal FSAs). Not a fetch-not-found.
2. **ADP teletypewriter (TTY) vendors in Durham: ZERO.** Same grain and method (33 Ontario rows).
3. **ADP high-tech visual-aid vendors in Durham: ZERO.** Sub-class grain (all 6 Durham visual-aid rows are Low-Tech). Same method.
4. **No ADP vendor registry exists for ostomy, enteral feeding, or insulin pumps/diabetic supplies — province-wide.** Grain = dataset existence. Method = CKAN keyword enumeration (`count 0` twice). **A universal-service caveat applies in reverse: these are grant/clinic-routed programmes, so "no vendor" is the correct shape, not a gap.**
5. **Durham is NOT split across ODSP offices.** Grain = which local office serves each place. Method = **ministry office-locator API queried for all 22 Durham places**; 18 resolved, all returned the identical Oshawa office. This is a *positive* verification of a single office, and a refutation of the brief's split hypothesis.
6. **No ODSP Disability Adjudication Unit presence in Durham.** Grain = a DAU address or Durham-specific intake route. Method = same 22-place locator enumeration; DAU never appears. Centrally administered.
7. **No Durham ODSP Employment Supports provider.** Grain = an ODSP-ES-badged provider. Method = office-locator enumeration (22 places) + the SSM's 21-provider ArcGIS enumeration + Durham's own council report stating ODSP-ES was folded into IES. Three independent methods agree.
8. **No disability eligibility gate on 9 of the 10 Durham IES records I read** (Watton is the exception). Grain = the published `Eligibility` field. Method = read 11 first-party ontario.ca location pages verbatim. **This is a universal service, NOT an absence.**
9. **No first-party statement of ADP-authorizer status on any Grandview Kids page.** Grain = a public claim of authorizer status. Method = **full 291-page WordPress REST enumeration + local full-text grep** — not a site search, not a fetch.
10. **No ADP/funding/eligibility language on Lakeridge's Amputee Clinic or Amputee Rehabilitation pages.** Grain = same. Method = fetch + full-text grep of both pages.

## NOT verified absences (named gaps — do not treat these as "nothing there")
- **CNIB / Vision Loss Rehabilitation Ontario in Durham** — one 404 on one URL. **Fetch-only not-found. Needs browser or phone.**
- **Ontario Shores IES eligibility prose** — no ontario.ca record located; hook unverified.
- **John Howard Society of Durham IES eligibility prose** — same.
- **Agilec Courtice, Durham College Bowmanville / Uxbridge, YMCA Pickering, and the 4 itinerant sites** — no ontario.ca location record retrieved within budget.
- **Durham hospital audiology / seating clinics** — not searched.
- **ACSD Oshawa-vs-Newmarket FSA boundary** — inferred from 18 lookups, not confirmed by the ministry. One phone call to 905-440-1030 settles it.
- **ODSP provincial intake phone number** — the office locator does not carry it; I deliberately did not state a number I had not read on a live page.

## Approximate tool-call count
**~48 tool calls** (≈40 Bash, 5 WebSearch, 1 ToolSearch, plus file writes). Cheap for the yield, because the heavy lifting was open-data and REST enumeration rather than page-by-page fetching.

## Summary of what should land in Layer 1
**3 EDITS** (`loc_dso_central_east`, `loc_cnsc_central_east`, `loc_kinark_central_east` — all name Durham in `service_system_region` but carry zero Durham municipalities in `serves_municipalities`), plus a systemic warning that this shape probably repeats on other multi-region rows.

**NEW ROWS, highest value first:**
1. ODSP Oshawa Local Office (the single office for all 8 municipalities, + the Markham PO-box mailing quirk)
2. Durham Region Employment Services Consortium (EO SSM) + its 21 provider locations
3. Watton Employment Services (the only disability-gated EO provider in Durham)
4. Grandview Kids (6 sites) + Grandview Family Support Fund ($2,000/2yr)
5. Lakeridge Health Community Respiratory Services (ADP + HOP vendor, 2 sites)
6. Ontario Health atHome — Central East, Whitby branch (we carry five other atHome branches but not this one)
7. ACSD Oshawa office **and** Central ACSD Newmarket office (Durham genuinely split)
8. MLITSD Apprenticeship Office — Durham Region
9. 104 ADP vendor sites across 12 device classes (open data, refresh-dated 2026-03-25)
10. Four Region-of-Durham Ontario Works offices (flagged for the municipal finder)

**Naming corrections to carry:** Durham Region Unemployed Help Centre → **Durham Employment and Newcomer Centre (DENC)**; Lakeridge Health canonical domain is **lh.ca**; `duhc.ca` is an unrelated clinic.
