# W1 Waterloo Region — Sub-agent A: ADP vendors/authorizers + ODSP offices

STATUS: **COMPLETE** (stub written on first tool call, re-saved five times as work progressed).

**Headline:** 13 ADP vendor CSVs enumerated in full (4,908 rows, March 2026 snapshot) → **203 Waterloo Region
rows**. **Wellesley Township has zero ADP vendors of any class.** Two ODSP local offices found with exact
addresses (Kitchener + Cambridge), lifted from the MCCSS locator's own AJAX endpoint. **No published ADP
authorizer register exists** — the list is issued by email from adp@ontario.ca, and the regional health
directory's authorizer category is empty. **KidsAbility — the Region of Waterloo's children's treatment
centre — is entirely absent from Layer 1.**

Area: Regional Municipality of Waterloo — Cambridge (incl. Galt/Preston/Hespeler), Kitchener, Waterloo,
North Dumfries (Ayr), Wellesley, Wilmot (New Hamburg, Baden, New Dundee, St. Agatha, Petersburg,
Mannheim, Philipsburg, Haysville), Woolwich (Elmira, St. Jacobs, Breslau, Conestogo, Bloomingdale,
Maryhill, West Montrose, Winterbourne, Floradale, Heidelberg).

## JOB 1 — ADP vendor registry (data.ontario.ca CKAN) — ENUMERATED, NOT GREPPED

**Method:** CKAN `package_search?q=assistive+devices` + `q=vendors` → 9 ADP vendor packages → `package_show` on
each → **13 English CSVs** (each also has a French twin; French ignored). All 13 downloaded with
`curl --compressed -sSL` to a namespaced scratch dir, then filtered LOCALLY on the `City` column against a
lookup of all seven municipalities **plus** every settlement/everyday name (Elmira, St. Jacobs, Breslau,
Conestogo, Bloomingdale, Maryhill, West Montrose, Winterbourne, Floradale, Heidelberg, Ayr, Branchton,
Roseville, New Hamburg, Baden, New Dundee, St. Agatha, Petersburg, Mannheim, Philipsburg, Haysville,
Wellesley, St. Clements, Linwood, Hawkesville, Wallenstein, Crosshill, Bamberg) **plus the historic city
names inside Cambridge (Galt, Preston, Hespeler)**.

**Currency evidence:** every one of the 13 resources carries CKAN `last_modified` = **2026-03-25**, and every
filename is stamped `..._en_march_2026.csv`. Package `metadata_modified` = 2026-03-25 for all nine packages.
So the register is a **March 2026 snapshot, ~5 months old as of 2026-08-21**. `update_frequency` is published
as an EMPTY string on all nine packages — the ministry states no cadence.

**Cross-check on the historic names:** the only Waterloo-Region-ish strings that occur ANYWHERE in the `City`
column across all 4,908 rows are `Cambridge`, `Kitchener`, `Waterloo`, `Elmira`, `New Hamburg`, `Ayr`.
**`Galt`, `Preston`, `Hespeler`, `St. Jacobs`, `Wellesley`, `Baden`, `Breslau`, `Conestogo`, `Heidelberg`,
`Linwood`, `St. Clements`, `New Dundee`, `Petersburg`, `Maryhill` appear ZERO times** — checked mechanically,
not by eye. (Decoys correctly excluded: `Waterdown`, `Waterford`, `Coldwater`.)

---

**Register totals: 4908 rows across the 13 English CSVs; 203 rows fall in Waterloo Region.**

### Respiratory equipment & supplies (PAP, compressors, suction, apnea monitors, airway clearance)
- CSV: `respiratory_devices_vendors_en_march_2026.csv` · **total rows province-wide: 1769** · **Waterloo Region rows: 61**
- City breakdown: {'Kitchener': 20, 'Waterloo': 10, 'Cambridge': 31}
- **ZERO in: North Dumfries, Wellesley, Wilmot, Woolwich**
- Rows:
  - **Home Sleep Care** — Positive Airway Pressure Systems — unit 11, 695 Coronation Boulevard, Cambridge N1R 7J9 — 519-755-4545 — jamie@homesleepcare.com; becky@homesleepcare.com
  - **InspiAIR Cambridge Inc.** — Airway Clearance Devices — unit 220, 450 Hespeler Road, Cambridge N1R 0E3 — 519-620-1819 — shane@inspiair.ca; cambridge@inspiair.ca
  - **InspiAIR Cambridge Inc.** — Apnea/Cardiorespiratory Monitors — unit 220, 450 Hespeler Road, Cambridge N1R 0E3 — 519-620-1819 — shane@inspiair.ca; cambridge@inspiair.ca
  - **InspiAIR Cambridge Inc.** — Compressors — unit 220, 450 Hespeler Road, Cambridge N1R 0E3 — 519-620-1819 — shane@inspiair.ca; cambridge@inspiair.ca
  - **InspiAIR Cambridge Inc.** — Positive Airway Pressure Systems — unit 220, 450 Hespeler Road, Cambridge N1R 0E3 — 519-620-1819 — shane@inspiair.ca; cambridge@inspiair.ca
  - **InspiAIR Cambridge Inc.** — Suction Devices — unit 220, 450 Hespeler Road, Cambridge N1R 0E3 — 519-620-1819 — shane@inspiair.ca; cambridge@inspiair.ca
  - **Mobility in Motion** — Airway Clearance Devices — unit 8, 1710 Bishop St N, Cambridge N1T 1T2 — 519-623-9930 — accounting@mobilityinmotion.net
  - **Mobility in Motion** — Apnea/Cardiorespiratory Monitors — unit 8, 1710 Bishop St N, Cambridge N1T 1T2 — 519-623-9930 — accounting@mobilityinmotion.net
  - **Mobility in Motion** — Compressors — unit 8, 1710 Bishop St N, Cambridge N1T 1T2 — 519-623-9930 — accounting@mobilityinmotion.net
  - **Mobility in Motion** — Positive Airway Pressure Systems — unit 8, 1710 Bishop St N, Cambridge N1T 1T2 — 519-623-9930 — accounting@mobilityinmotion.net
  - **Mobility in Motion** — Suction Devices — unit 8, 1710 Bishop St N, Cambridge N1T 1T2 — 519-623-9930 — accounting@mobilityinmotion.net
  - **Ontario Home Health** — Airway Clearance Devices — 116-1515 King St E, Cambridge N3H 3R6 — 519-624-7587 — adp@ontariohomehealth.ca
  - **Ontario Home Health** — Apnea/Cardiorespiratory Monitors — 116-1515 King St E, Cambridge N3H 3R6 — 519-624-7587 — adp@ontariohomehealth.ca
  - **Ontario Home Health** — Compressors — 116-1515 King St E, Cambridge N3H 3R6 — 519-624-7587 — adp@ontariohomehealth.ca
  - **Ontario Home Health** — Positive Airway Pressure Systems — 116-1515 King St E, Cambridge N3H 3R6 — 519-624-7587 — adp@ontariohomehealth.ca
  - **Ontario Home Health** — Suction Devices — 116-1515 King St E, Cambridge N3H 3R6 — 519-624-7587 — adp@ontariohomehealth.ca
  - **Preston Medical Pharmacy** — Airway Clearance Devices — 125 Waterloo St S, Cambridge N3H 1N3 — 519-653-1870 — prestonmed@rogers.com
  - **Preston Medical Pharmacy** — Apnea/Cardiorespiratory Monitors — 125 Waterloo St S, Cambridge N3H 1N3 — 519-653-1870 — prestonmed@rogers.com
  - **Preston Medical Pharmacy** — Compressors — 125 Waterloo St S, Cambridge N3H 1N3 — 519-653-1870 — prestonmed@rogers.com
  - **Preston Medical Pharmacy** — Positive Airway Pressure Systems — 125 Waterloo St S, Cambridge N3H 1N3 — 519-653-1870 — prestonmed@rogers.com
  - **Preston Medical Pharmacy** — Suction Devices — 125 Waterloo St S, Cambridge N3H 1N3 — 519-653-1870 — prestonmed@rogers.com
  - **Vitalaire** — Airway Clearance Devices — 350 Conestoga Boulevard, Cambridge N1R 0B4 — 519-744-4104 — cavitalaire-hoc-ontariofunding@airliquide.com
  - **Vitalaire** — Apnea/Cardiorespiratory Monitors — 350 Conestoga Boulevard, Cambridge N1R 0B4 — 519-744-4104 — cavitalaire-hoc-ontariofunding@airliquide.com
  - **Vitalaire** — Compressors — 350 Conestoga Boulevard, Cambridge N1R 0B4 — 519-744-4104 — cavitalaire-hoc-ontariofunding@airliquide.com
  - **Vitalaire** — Positive Airway Pressure Systems — 350 Conestoga Boulevard, Cambridge N1R 0B4 — 519-744-4104 — cavitalaire-hoc-ontariofunding@airliquide.com
  - **Vitalaire** — Suction Devices — 350 Conestoga Boulevard, Cambridge N1R 0B4 — 519-744-4104 — cavitalaire-hoc-ontariofunding@airliquide.com
  - **Wellwise by Shoppers Drug Mart** — Airway Clearance Devices — unit B3, 1 Hespeler Rd, Cambridge N1R 8L4 — 519-624-6020 — adpcommunications@wellwise.ca
  - **Wellwise by Shoppers Drug Mart** — Apnea/Cardiorespiratory Monitors — unit B3, 1 Hespeler Rd, Cambridge N1R 8L4 — 519-624-6020 — adpcommunications@wellwise.ca
  - **Wellwise by Shoppers Drug Mart** — Compressors — unit B3, 1 Hespeler Rd, Cambridge N1R 8L4 — 519-624-6020 — adpcommunications@wellwise.ca
  - **Wellwise by Shoppers Drug Mart** — Positive Airway Pressure Systems — unit B3, 1 Hespeler Rd, Cambridge N1R 8L4 — 519-624-6020 — adpcommunications@wellwise.ca
  - **Wellwise by Shoppers Drug Mart** — Suction Devices — unit B3, 1 Hespeler Rd, Cambridge N1R 8L4 — 519-624-6020 — adpcommunications@wellwise.ca
  - **Canadian Home Healthcare Inc.** — Airway Clearance Devices — 647 King St W, Kitchener N2G 1C9 — 519-576-6544 — info@canadianhomehealthcare.ca
  - **Canadian Home Healthcare Inc.** — Apnea/Cardiorespiratory Monitors — 647 King St W, Kitchener N2G 1C9 — 519-576-6544 — info@canadianhomehealthcare.ca
  - **Canadian Home Healthcare Inc.** — Compressors — 647 King St W, Kitchener N2G 1C9 — 519-576-6544 — info@canadianhomehealthcare.ca
  - **Canadian Home Healthcare Inc.** — Positive Airway Pressure Systems — 647 King St W, Kitchener N2G 1C9 — 519-576-6544 — info@canadianhomehealthcare.ca
  - **Canadian Home Healthcare Inc.** — Suction Devices — 647 King St W, Kitchener N2G 1C9 — 519-576-6544 — info@canadianhomehealthcare.ca
  - **ProResp Inc.** — Airway Clearance Devices — 340 - 1193 Fischer Hallman Rd, Kitchener N2R 0H3 — 519-886-0202 — adpmessages@proresp.com
  - **ProResp Inc.** — Apnea/Cardiorespiratory Monitors — 340 - 1193 Fischer Hallman Rd, Kitchener N2R 0H3 — 519-886-0202 — adpmessages@proresp.com
  - **ProResp Inc.** — Compressors — 340 - 1193 Fischer Hallman Rd, Kitchener N2R 0H3 — 519-886-0202 — adpmessages@proresp.com
  - **ProResp Inc.** — Positive Airway Pressure Systems — 340 - 1193 Fischer Hallman Rd, Kitchener N2R 0H3 — 519-886-0202 — adpmessages@proresp.com
  - **ProResp Inc.** — Suction Devices — 340 - 1193 Fischer Hallman Rd, Kitchener N2R 0H3 — 519-886-0202 — adpmessages@proresp.com
  - **Sleep Management Group (West) Ltd.** — Airway Clearance Devices — 25 Bruce St, Kitchener N2B 1Y4 — 519-741-0099 — efradgley@sleepmanagement.ca
  - **Sleep Management Group (West) Ltd.** — Apnea/Cardiorespiratory Monitors — 25 Bruce St, Kitchener N2B 1Y4 — 519-741-0099 — efradgley@sleepmanagement.ca
  - **Sleep Management Group (West) Ltd.** — Compressors — 25 Bruce St, Kitchener N2B 1Y4 — 519-741-0099 — efradgley@sleepmanagement.ca
  - **Sleep Management Group (West) Ltd.** — Positive Airway Pressure Systems — 25 Bruce St, Kitchener N2B 1Y4 — 519-741-0099 — efradgley@sleepmanagement.ca
  - **Sleep Management Group (West) Ltd.** — Suction Devices — 25 Bruce St, Kitchener N2B 1Y4 — 519-741-0099 — efradgley@sleepmanagement.ca
  - **Wellwise by Shoppers Drug Mart** — Airway Clearance Devices — 379 Gage Ave, Kitchener N2M 5E2 — 519-579-6200 — adpcommunications@wellwise.ca
  - **Wellwise by Shoppers Drug Mart** — Apnea/Cardiorespiratory Monitors — 379 Gage Ave, Kitchener N2M 5E2 — 519-579-6200 — adpcommunications@wellwise.ca
  - **Wellwise by Shoppers Drug Mart** — Compressors — 379 Gage Ave, Kitchener N2M 5E2 — 519-579-6200 — adpcommunications@wellwise.ca
  - **Wellwise by Shoppers Drug Mart** — Positive Airway Pressure Systems — 379 Gage Ave, Kitchener N2M 5E2 — 519-579-6200 — adpcommunications@wellwise.ca
  - **Wellwise by Shoppers Drug Mart** — Suction Devices — 379 Gage Ave, Kitchener N2M 5E2 — 519-579-6200 — adpcommunications@wellwise.ca
  - **Home Sleep Care** — Airway Clearance Devices — 28 Laurel Street, Waterloo N2J 2H2 — 519-570-9600 — becky@homesleepcare.com
  - **Home Sleep Care** — Apnea/Cardiorespiratory Monitors — 28 Laurel Street, Waterloo N2J 2H2 — 519-570-9600 — becky@homesleepcare.com
  - **Home Sleep Care** — Compressors — 28 Laurel Street, Waterloo N2J 2H2 — 519-570-9600 — becky@homesleepcare.com
  - **Home Sleep Care** — Positive Airway Pressure Systems — 28 Laurel Street, Waterloo N2J 2H2 — 519-570-9600 — becky@homesleepcare.com
  - **Home Sleep Care** — Suction Devices — 28 Laurel Street, Waterloo N2J 2H2 — 519-570-9600 — becky@homesleepcare.com
  - **Medigas** — Airway Clearance Devices — unit 6, 133 Weber St N, Waterloo N2J 3G9 — 519-893-3250 — Wendy.Southall@linde.com
  - **Medigas** — Apnea/Cardiorespiratory Monitors — unit 6, 133 Weber St N, Waterloo N2J 3G9 — 519-893-3250 — Wendy.Southall@linde.com
  - **Medigas** — Compressors — unit 6, 133 Weber St N, Waterloo N2J 3G9 — 519-893-3250 — Wendy.Southall@linde.com
  - **Medigas** — Positive Airway Pressure Systems — unit 6, 133 Weber St N, Waterloo N2J 3G9 — 519-893-3250 — Wendy.Southall@linde.com
  - **Medigas** — Suction Devices — unit 6, 133 Weber St N, Waterloo N2J 3G9 — 519-893-3250 — Wendy.Southall@linde.com

### Mobility aids (ambulation aids, seating, manual + power wheelchairs)
- CSV: `mobility_devices_vendors_en_march_2026.csv` · **total rows province-wide: 1173** · **Waterloo Region rows: 45**
- City breakdown: {'Cambridge': 20, 'Kitchener': 16, 'New Hamburg': 4, 'Waterloo': 5}
- **ZERO in: North Dumfries, Wellesley, Woolwich**
- Rows:
  - **Mobility in Motion** — Ambulation Aids — unit 8, 1710 Bishop St N, Cambridge N1T 1T2 — 519-623-9930 — accounting@mobilityinmotion.net
  - **Mobility in Motion** — Seating — unit 8, 1710 Bishop St N, Cambridge N1T 1T2 — 519-623-9930 — accounting@mobilityinmotion.net
  - **Mobility in Motion** — Wheelchairs (Manual) — unit 8, 1710 Bishop St N, Cambridge N1T 1T2 — 519-623-9930 — accounting@mobilityinmotion.net
  - **Mobility in Motion** — Wheelchairs (Power) — unit 8, 1710 Bishop St N, Cambridge N1T 1T2 — 519-623-9930 — accounting@mobilityinmotion.net
  - **Ontario Home Health** — Ambulation Aids — 116-1515 King St E, Cambridge N3H 3R6 — 519-624-7587 — adp@ontariohomehealth.ca
  - **Ontario Home Health** — Seating — 116-1515 King St E, Cambridge N3H 3R6 — 519-624-7587 — adp@ontariohomehealth.ca
  - **Ontario Home Health** — Wheelchairs (Manual) — 116-1515 King St E, Cambridge N3H 3R6 — 519-624-7587 — adp@ontariohomehealth.ca
  - **Ontario Home Health** — Wheelchairs (Power) — 116-1515 King St E, Cambridge N3H 3R6 — 519-624-7587 — adp@ontariohomehealth.ca
  - **Preston Medical Pharmacy** — Ambulation Aids — 125 Waterloo St S, Cambridge N3H 1N3 — 519-653-1870 — prestonmed@rogers.com
  - **Preston Medical Pharmacy** — Seating — 125 Waterloo St S, Cambridge N3H 1N3 — 519-653-1870 — prestonmed@rogers.com
  - **Preston Medical Pharmacy** — Wheelchairs (Manual) — 125 Waterloo St S, Cambridge N3H 1N3 — 519-653-1870 — prestonmed@rogers.com
  - **Preston Medical Pharmacy** — Wheelchairs (Power) — 125 Waterloo St S, Cambridge N3H 1N3 — 519-653-1870 — prestonmed@rogers.com
  - **Wellness & Mobility Inc.** — Ambulation Aids — unit 4, 275 Sheldon Dr, Cambridge N1T 1A3 — 519-733-2666 — samantha@wami.ca
  - **Wellness & Mobility Inc.** — Seating — unit 4, 275 Sheldon Dr, Cambridge N1T 1A3 — 519-733-2666 — samantha@wami.ca
  - **Wellness & Mobility Inc.** — Wheelchairs (Manual) — unit 4, 275 Sheldon Dr, Cambridge N1T 1A3 — 519-733-2666 — samantha@wami.ca
  - **Wellness & Mobility Inc.** — Wheelchairs (Power) — unit 4, 275 Sheldon Dr, Cambridge N1T 1A3 — 519-733-2666 — samantha@wami.ca
  - **Wellwise by Shoppers Drug Mart** — Ambulation Aids — unit B3, 1 Hespeler Rd, Cambridge N1R 8L4 — 519-624-6020 — adpcommunications@wellwise.ca
  - **Wellwise by Shoppers Drug Mart** — Seating — unit B3, 1 Hespeler Rd, Cambridge N1R 8L4 — 519-624-6020 — adpcommunications@wellwise.ca
  - **Wellwise by Shoppers Drug Mart** — Wheelchairs (Manual) — unit B3, 1 Hespeler Rd, Cambridge N1R 8L4 — 519-624-6020 — adpcommunications@wellwise.ca
  - **Wellwise by Shoppers Drug Mart** — Wheelchairs (Power) — unit B3, 1 Hespeler Rd, Cambridge N1R 8L4 — 519-624-6020 — adpcommunications@wellwise.ca
  - **Motion Kitchener** — Ambulation Aids — 1362 Victoria St N, Kitchener N2B 3E2 — 855-358-0414 — DThomas@Motionspecialties.com
  - **Motion Kitchener** — Seating — 1362 Victoria St N, Kitchener N2B 3E2 — 855-358-0414 — DThomas@Motionspecialties.com
  - **Motion Kitchener** — Wheelchairs (Manual) — 1362 Victoria St N, Kitchener N2B 3E2 — 855-358-0414 — DThomas@Motionspecialties.com
  - **Motion Kitchener** — Wheelchairs (Power) — 1362 Victoria St N, Kitchener N2B 3E2 — 855-358-0414 — DThomas@Motionspecialties.com
  - **National Home Health Care** — Ambulation Aids — 148 Weber St E, Kitchener N2H 1C9 — 519-578-3188 — tracy@nationalhomehealthcare.ca
  - **National Home Health Care** — Seating — 148 Weber St E, Kitchener N2H 1C9 — 519-578-3188 — tracy@nationalhomehealthcare.ca
  - **National Home Health Care** — Wheelchairs (Manual) — 148 Weber St E, Kitchener N2H 1C9 — 519-578-3188 — tracy@nationalhomehealthcare.ca
  - **National Home Health Care** — Wheelchairs (Power) — 148 Weber St E, Kitchener N2H 1C9 — 519-578-3188 — tracy@nationalhomehealthcare.ca
  - **Silver Cross** — Ambulation Aids — C - 569 Lancaster St. W., Kitchener N2K 3M9 — 519-513-2429 — Dimitrios@silvercross.com
  - **Silver Cross** — Seating — C - 569 Lancaster St. W., Kitchener N2K 3M9 — 519-513-2429 — Dimitrios@silvercross.com
  - **Silver Cross** — Wheelchairs (Manual) — C - 569 Lancaster St. W., Kitchener N2K 3M9 — 519-513-2429 — Dimitrios@silvercross.com
  - **Silver Cross** — Wheelchairs (Power) — C - 569 Lancaster St. W., Kitchener N2K 3M9 — 519-513-2429 — Dimitrios@silvercross.com
  - **Wellwise by Shoppers Drug Mart** — Ambulation Aids — 379 Gage Ave, Kitchener N2M 5E2 — 519-579-6200 — adpcommunications@wellwise.ca
  - **Wellwise by Shoppers Drug Mart** — Seating — 379 Gage Ave, Kitchener N2M 5E2 — 519-579-6200 — adpcommunications@wellwise.ca
  - **Wellwise by Shoppers Drug Mart** — Wheelchairs (Manual) — 379 Gage Ave, Kitchener N2M 5E2 — 519-579-6200 — adpcommunications@wellwise.ca
  - **Wellwise by Shoppers Drug Mart** — Wheelchairs (Power) — 379 Gage Ave, Kitchener N2M 5E2 — 519-579-6200 — adpcommunications@wellwise.ca
  - **Town Square Pharmacy Ltd.** — Ambulation Aids — K - 100 Mill St., New Hamburg N3A 1R1 — 519-662-9995 — frontstaff.ps758@gmail.com
  - **Town Square Pharmacy Ltd.** — Seating — K - 100 Mill St., New Hamburg N3A 1R1 — 519-662-9995 — frontstaff.ps758@gmail.com
  - **Town Square Pharmacy Ltd.** — Wheelchairs (Manual) — K - 100 Mill St., New Hamburg N3A 1R1 — 519-662-9995 — frontstaff.ps758@gmail.com
  - **Town Square Pharmacy Ltd.** — Wheelchairs (Power) — K - 100 Mill St., New Hamburg N3A 1R1 — 519-662-9995 — frontstaff.ps758@gmail.com
  - **Westmount Place Pharmacy** — Ambulation Aids — unit D1, 50 Westmount Rd N, Waterloo N2L 2R5 — 519-886-7670 — pharmasave9724@gmail.com
  - **Wilder Medical Home Care Centre** — Ambulation Aids — unit 2, 85 Northland Rd, Waterloo N2V 1Y8 — 519-888-0618 — chris@wildermobility.com
  - **Wilder Medical Home Care Centre** — Seating — unit 2, 85 Northland Rd, Waterloo N2V 1Y8 — 519-888-0618 — chris@wildermobility.com
  - **Wilder Medical Home Care Centre** — Wheelchairs (Manual) — unit 2, 85 Northland Rd, Waterloo N2V 1Y8 — 519-888-0618 — chris@wildermobility.com
  - **Wilder Medical Home Care Centre** — Wheelchairs (Power) — unit 2, 85 Northland Rd, Waterloo N2V 1Y8 — 519-888-0618 — chris@wildermobility.com

### Hearing aids and FM systems
- CSV: `hearing_aids_vendors_en_march_2026.csv` · **total rows province-wide: 1145** · **Waterloo Region rows: 53**
- City breakdown: {'Kitchener': 23, 'Waterloo': 10, 'Elmira': 4, 'New Hamburg': 3, 'Cambridge': 12, 'Ayr': 1}
- **ZERO in: Wellesley**
- Rows:
  - **Raindrop Hearing Clinic Incorporated** — Hearing Aids — unit 204, 45 Stanley St, Ayr N0B 1E0 — 519-442-4000 — cabilling@amplifon.com
  - **Cambridge Audiology** — Hearing Aids — unit 2, 697 Coronation Blvd, Cambridge N1R 3G5 — 519-624-2230 — achaves@hearing.ca
  - **Cambridge Hearing Centre** — Hearing Aids — unit 107, 7 Grand Ave S, Cambridge N1S 2L3 — 519-621-4327 — cathy@cambridgehearing.ca
  - **HearingLife** — Hearing Aids — 1 Hespeler Rd, Cambridge N1R 8L4 — 519-624-9092 — clinicsupport@hearinglife.ca
  - **HearingLife** — Hearing Aids — 190 St. Andrew St, Cambridge N1S 1N5 — 519-624-2002 — clinicsupport@hearinglife.ca
  - **Hometown Hearing Centre** — Hearing Aids — unit 201, 614 Coronation Blvd, Cambridge N1R 3E8 — 519-621-7327 — cathy@cambridgehearing.ca
  - **Hometown Hearing Centre** — Hearing Aids — unit 105, 182 Pinebush Rd., Cambridge N1R 8J8 — 226-218-0734 — cathy@hometownhearing.ca
  - **New Hope Hearing** — Hearing Aids — unit B2, 101 Holiday Inn Dr, Cambridge N3C 1Z3 — 519-220-1441 — lisa@newhopehearing.ca
  - **Serenity Hearing** — Hearing Aids — unit B3, 350 Conestoga Blvd, Cambridge N1R 7L7 — 519-620-4327 — albert.marshall@hearrightcanada.ca
  - **South Cambridge HearCANADA** — Hearing Aids — unit 2, 115 Dundas St N, Cambridge N1R 5N6 — 647-990-4919 — southcambridgehearcanada@gmail.com
  - **Total Hearing Centre** — Hearing Aids — 667 Coronation Boulevard, Cambridge N1R 3G4 — 519-622-1259 — cambridge@totalhearingcentre.com
  - **Umbrella Hearing (Cambridge) Inc.** — Hearing Aids — 167 Hespeler Rd, Cambridge N2E 0B7 — 519-404-9288 — lucas.mcivor@hearrightcanada.ca
  - **Whisper Audiology** — Hearing Aids — 460 Hespeler Rd 201, Cambridge N1R 0E3 — 905-643-4999 — whisperaudiology@gmail.com
  - **Arnold Hearing Centres** — Hearing Aids — unit E3, 315 Arthur Street South, Elmira N3B 3L5 — 519-669-3131 — chris.arnold@arnoldhearing.ca; elmira@arnoldhearing.ca
  - **Bauer Hearing** — Hearing Aids — unit 7A, 25 Industrial Dr, Elmira N3B 3K3 — 519-669-9919 — office@bauerhearing.com
  - **Juliane C. Shantz Audiologist Inc.** — Hearing Aids — unit 101, 69 Arthur St S, Elmira N3B 1X7 — 519-669-4425 — Juliane@earandhearingclinic.com
  - **Perfect Pitch Hearing Inc.** — Hearing Aids — unit A, 29 Church St W, Elmira N3B 1M2 — 519-210-3030 — perfectpitchhearing@gmail.com
  - **Amplifon** — Hearing Aids — 16 Andrew St, Kitchener N2R 5R2 — 519-804-9233 — cabilling@amplifon.com
  - **Arnold Hearing Centres** — Hearing Aids — unit 18B, 421 Greenbrook Drive, Kitchener N2M 4K1 — 519-743-2323 — chris.arnold@arnoldhearing.ca
  - **AurisCare Hearing** — Hearing Aids — unit 110, 875 Highland Road West, Kitchener N2N 2Y2 — 519-977-2299 — hear@auriscare.ca; rgeorge@auriscare.ca
  - **Canadian Hearing Services** — Hearing Aids — unit 120, 200 Ottawa St N, Kitchener N2H 3K5 — 519-744-6901 — SGreeff@chs.ca
  - **Centre for Better Hearing (Kitchener) Inc., The** — Hearing Aids — 1501 Weber St E, Kitchener N2A 1A5 — 519-893-7663 — tcbh@live.ca
  - **Centre for Better Hearing (Kitchener) Inc., The** — Hearing Aids — unit 401, 564 Belmont Ave. W., Kitchener N2M 5N6 — 519-893-7663 — tcbh@live.ca
  - **Connect Hearing** — Hearing Aids — unit 10, 324 Highland Rd W, Kitchener N2M 5G2 — 519-744-4321 — ARSupport@connecthearing.ca
  - **Connect Hearing** — Hearing Aids — unit 105, 751 Victoria St S, Kitchener N2M 5N4 — 519-741-5852 — ARSupport@connecthearing.ca
  - **Costco Wholesale Canada Ltd.** — Hearing Aids — 4438 King St E, Kitchener N2P 2G4 — 519-650-6235 — hearingaidcanada@costco.com
  - **Cure Hearing Centre** — Hearing Aids — unit 207A, 7 Duke St W, Kitchener N2H 6N7 — 519-489-0320 — curehearingcentre@gmail.com
  - **Discover Hearing Centre** — Hearing Aids — unit 9, 450 Westheights Dr, Kitchener N2N 2B9 — 519-574-8223 — discoverhearingcentre@gmail.com
  - **Forest Hill Hearing Inc.** — Hearing Aids — unit 18B, 421 Greenbrook Dr, Kitchener N2M 4K1 — 519-743-2323 — jo@foresthillhearing.com
  - **Harold K. Arnold Hearing Aids Limited** — Hearing Aids — unit 18, 385 Frederick St, Kitchener N2H 2N6 — 519-742-9494 — chris.arnold@arnoldhearing.ca
  - **Healthy Hearing Centre Kitchener Inc.** — Hearing Aids — unit 105, 123 Pioneer Dr, Pioneer Park Plaza, Kitchener N2P 2A3 — 519-748-2888 — albert.marshall@hearrightcanada.ca
  - **Hearing Solutions** — Hearing Aids — unit K008A, 2960 Kingsway Dr, Kitchener N2C 1X1 — 519-747-2178 — rabish@hearingsolutions.ca
  - **HearingLife** — Hearing Aids — unit A1A, 1400 Weber St E, Kitchener N2A 3Z8 — 519-696-2727 — clinicsupport@hearinglife.ca
  - **HearingLife** — Hearing Aids — unit 16, 500 Fairway Rd S, Kitchener N2C 1X3 — 519-748-9292 — clinicsupport@hearinglife.ca
  - **HearingLife** — Hearing Aids — 710 Belmont Ave W, Kitchener N2M 1P3 — 519-896-2224 — clinicsupport@hearinglife.ca
  - **Juliane C. Shantz Audiologist Inc.** — Hearing Aids — unit 629, 1187 Fisher-Hallman Rd, Building 600, 2nd Floor, Kitchener N2E 4H9 — 519-743-7000 — Juliane@earandhearingclinic.com
  - **Kitchener Waterloo Hearing and Balance Centre** — Hearing Aids — unit 406, 564 Belmont Ave W, Kitchener N2M 5N6 — 519-208-2522 — msasghar@yahoo.com
  - **TRI-CITY Hearing and Balance Care** — Hearing Aids — 535 Park St, Kitchener N2G 1N8 — 519-208-1560 — tricityhearingandbalancecare@outlook.com
  - **Total Hearing Centre** — Hearing Aids — unit 29C, 1005 Ottawa St N, Kitchener N2A 1H2 — 519-342-2412 — kitchener@totalhearingcentre.com
  - **Trust Hearing Clinic Inc.** — Hearing Aids — 96 Highland Rd W, Kitchener N2M 3B5 — 519-208-5511 — justinjon@trusthearing.ca
  - **Arnold Hearing Centres** — Hearing Aids — 3 Waterloo St., New Hamburg N3A 1S3 — 519-897-4327 — chris.arnold@arnoldhearing.ca; newhamburg@arnoldhearing.ca
  - **Hear Well Be Well** — Hearing Aids — unit 5, 174 Union St., New Hamburg N3A 1R5 — 519-390-3300 — john.tiede@hearwellbewell.ca
  - **HearingLife Canada** — Hearing Aids — unit 5, 10 Waterloo St, New Hamburg N3A 1V5 — 519-662-6884 — clinicsupport@hearinglife.ca; remittances@hearinglife.ca
  - **Amplifon** — Hearing Aids — unit 403, 430 The Boardwalk, Waterloo N2T 0C1 — 519-208-0233 — cabilling@amplifon.com
  - **Amplifon** — Hearing Aids — unit 407, 435 The Boardwalk, Waterloo N2T 0C2 — 519-904-3714 — cabilling@amplifon.com
  - **Arnold Hearing Centres** — Hearing Aids — unit 103, 585 Weber St. N, Waterloo N2V 1V8 — 519-896-2654 — chris.arnold@arnoldhearing.ca
  - **Complete Hearing Health Ltd.** — Hearing Aids — unit 204, 50 Westmount Rd N, Waterloo N2L 2R5 — 519-896-2654 — dhewie@ieee.org; kw@completehearing.ca
  - **Costco Wholesale Canada Ltd.** — Hearing Aids — 930 Erb St, Waterloo N2J 3Z4 — 226-215-1125 — hearingaidcanada@costco.com
  - **Creekside Hearing** — Hearing Aids — unit 205, 600 Laurelwood Dr,, Waterloo N2V 2S7 — 519-803-1200 — info@creeksidehearing.ca
  - **Hear Right Canada** — Hearing Aids — unit 905, 570 University Ave. E, Waterloo N2K 4P2 — 519-886-2416 — albert.marshall@hearrightcanada.ca; Madeleine.Ritchie@hearrightcanada.ca
  - **HearCANADA** — Hearing Aids — unit 3, 94 Bridgeport Road East, Waterloo N2J 2J9 — 613-728-4327 — ar.ca@wsa.com
  - **HearingLife** — Hearing Aids — unit 304, 99 Northfield Dr E, Waterloo N2K 3P9 — 519-725-8700 — clinicsupport@hearinglife.ca
  - **HearingLife Canada** — Hearing Aids — 128 Erb St W, Waterloo N2L 1T8 — 519-745-5888 — clinicsupport@hearinglife.ca; remittances@hearinglife.ca

### Visual aids (low-tech + high-tech)
- CSV: `visual_aids_vendors_en_march_2026.csv` · **total rows province-wide: 198** · **Waterloo Region rows: 11**
- City breakdown: {'Waterloo': 5, 'Kitchener': 4, 'Cambridge': 1, 'Ayr': 1}
- **ZERO in: Wellesley, Wilmot, Woolwich**
- Rows:
  - **Dr. Macmillan, Heather** — Visual Aids (Low-Tech) — unit 200, 45 Northumberland St, Ayr N0B 1E0 — 519-632-7888 — joanne.drmacmillan@rogers.com
  - **Cambridge Eye Care** — Visual Aids (Low-Tech) — 14 - 350 Conestoga Blvd., Cambridge N1R 7L7 — 519-624-2020 — info@cambridgeeyecare.com
  - **A Vision Above Inc.** — Visual Aids (Low-Tech) — unit 501b, 31 Kingsbury Dr, Kitchener N2A 0K5 — 226-777-5996 — landsdowne2017@gmail.com
  - **E. Dyck Opticians** — Visual Aids (Low-Tech) — unit 23B24, 385 Frederick St, Kitchener N2H 2P2 — 519-745-9741 — thelensgrinder@yahoo.ca
  - **Visual Sense Eye Care** — Visual Aids (High-Tech) — unit 202, 385 Fairway Rd S, Kitchener N2C 2N9 — 519-208-2040 — dr.tpolonenko@visual-sense.ca
  - **Visual Sense Eye Care** — Visual Aids (Low-Tech) — unit 202, 385 Fairway Rd S, Kitchener N2C 2N9 — 519-208-2040 — dr.tpolonenko@visual-sense.ca
  - **Access Vision Communications** — Visual Aids (High-Tech) — unit 11, 496 Albert St, Parkdale Plaza, Waterloo N2L 3V4 — 519-584-0268 — accessvision1995@gmail.com
  - **Access Vision Communications** — Visual Aids (Low-Tech) — unit 11, 496 Albert St, Parkdale Plaza, Waterloo N2L 3V4 — 519-584-0268 — accessvision1995@gmail.com
  - **IRIS The Visual Group Western Canada Inc.** — Visual Aids (Low-Tech) — unit 108, 95 King St S, Waterloo N2J 5A2 — 519-725-3937 — richard.casselli@iris.ca
  - **School Of Optometry-Centre For Sight Enhancement** — Visual Aids (High-Tech) — University Of Waterloo, Waterloo N2L 3G1 — 519-888-4708 — kdsnell@uwaterloo.ca
  - **School Of Optometry-Centre For Sight Enhancement** — Visual Aids (Low-Tech) — University Of Waterloo, Waterloo N2L 3G1 — 519-888-4708 — kdsnell@uwaterloo.ca

### Home oxygen therapy
- CSV: `home_oxygen_vendors_en_march_2026.csv` · **total rows province-wide: 155** · **Waterloo Region rows: 9**
- City breakdown: {'Kitchener': 2, 'Cambridge': 6, 'Waterloo': 1}
- **ZERO in: North Dumfries, Wellesley, Wilmot, Woolwich**
- Rows:
  - **InspiAIR Cambridge Inc.** — Home Oxygen — unit 220, 450 Hespeler Road, Cambridge N1R 0E3 — 519-620-1819 — shane@inspiair.ca; cambridge@inspiair.ca
  - **Med-E-Ox/Mobility in Motion** — Home Oxygen — unit 7&8, 1710 Bishop St N, Cambridge N1T 1T2 — 519-623-9930 — accounting@mobilityinmotion.net
  - **Medigas** — Home Oxygen — 679 Coronation Boulevard, Cambridge N1R 3G5 — 519-620-7311 — Wendy.Southall@linde.com
  - **Mobility in Motion** — Home Oxygen — unit 7, 1710 Bishop St N, Cambridge N1T 1T2 — 519-623-9930 — accounting@mobilityinmotion.net
  - **Ontario Home Health** — Home Oxygen — 116-1515 King St E, Cambridge N3H 3R6 — 519-624-7587 — adp@ontariohomehealth.ca
  - **Vitalaire** — Home Oxygen — 350 Conestoga Boulevard, Cambridge N1R 0B4 — 519-744-4104 — cavitalaire-hoc-ontariofunding@airliquide.com
  - **Canadian Home Healthcare Inc.** — Home Oxygen — 647 King St W, Kitchener N2G 1C9 — 519-576-6544 — info@canadianhomehealthcare.ca
  - **ProResp Inc.** — Home Oxygen — 340 - 1193 Fischer Hallman Rd, Kitchener N2R 0H3 — 519-886-0202 — adpmessages@proresp.com
  - **Medigas** — Home Oxygen — unit 6, 133 Weber St N, Waterloo N2J 3G9 — 519-893-3250 — Wendy.Southall@linde.com

### Communication aids (AAC) — CLINICS + INDIVIDUAL AUTHORIZERS
- CSV: `communication_aids_vendors_en_march_2026.csv` · **total rows province-wide: 88** · **Waterloo Region rows: 6**
- City breakdown: {'Waterloo': 4, 'Kitchener': 2}
- **ZERO in: Cambridge, North Dumfries, Wellesley, Wilmot, Woolwich**
- Rows:
  - **Grand River Hospital** — Communication Aids (Clinics) — 3570 King St E, PO Box 9056, Communication Technology Centre, Kitchener N2A 2W1 — 519-894-8360 — CTC@grhosp.on.ca
  - **Grand River Hospital** — Communication Aids (Individual Authorizers) — 3570 King St E, PO Box 9056, Communication Technology Centre, Kitchener N2A 2W1 — 519-894-8360 — CTC@grhosp.on.ca
  - **Access Vision Communications** — Communication Aids (Clinics) — unit 11, 496 Albert St, Parkdale Plaza, Waterloo N2L 3V4 — 519-584-0268 — accessvision1995@gmail.com
  - **Access Vision Communications** — Communication Aids (Individual Authorizers) — unit 11, 496 Albert St, Parkdale Plaza, Waterloo N2L 3V4 — 519-584-0268 — accessvision1995@gmail.com
  - **Kidsability Centre For Child Development** — Communication Aids (Clinics) — 500 Hallmark Dr., Technical Resources Program, Attn: Lauren Stoveld, Waterloo N2K 3P5 — 519-886-8886 — lstoveld@kidsability.ca
  - **Kidsability Centre For Child Development** — Communication Aids (Individual Authorizers) — 500 Hallmark Dr., Technical Resources Program, Attn: Lauren Stoveld, Waterloo N2K 3P5 — 519-886-8886 — lstoveld@kidsability.ca

### Cochlear-implant replacement speech processor
- CSV: `hearing_implants_vendors_en_march_2026.csv` · **total rows province-wide: 79** · **Waterloo Region rows: 5**
- City breakdown: {'Waterloo': 2, 'New Hamburg': 1, 'Elmira': 1, 'Kitchener': 1}
- **ZERO in: Cambridge, North Dumfries, Wellesley**
- Rows:
  - **Juliane C. Shantz Audiologist Inc.** — Hearing Implant — unit 101, 69 Arthur St S, Elmira N3B 1X7 — 519-669-4425 — Juliane@earandhearingclinic.com
  - **Juliane C. Shantz Audiologist Inc.** — Hearing Implant — unit 629, 1187 Fisher-Hallman Rd, Building 600, 2nd Floor, Kitchener N2E 4H9 — 519-743-7000 — Juliane@earandhearingclinic.com
  - **HearingLife Canada** — Hearing Implant — unit 5, 10 Waterloo St, New Hamburg N3A 1V5 — 519-662-6884 — clinicsupport@hearinglife.ca; remittances@hearinglife.ca
  - **Hear Right Canada** — Hearing Implant — unit 905, 570 University Ave. E, Waterloo N2K 4P2 — 519-886-2416 — albert.marshall@hearrightcanada.ca; Madeleine.Ritchie@hearrightcanada.ca
  - **HearCANADA** — Hearing Implant — unit 3, 94 Bridgeport Road East, Waterloo N2J 2J9 — 613-728-4327 — ar.ca@wsa.com

### Garments & pumps (lymphedema, hypertrophic scar)
- CSV: `pressure_modification_devices_vendors_en_march_2026.csv` · **total rows province-wide: 88** · **Waterloo Region rows: 5**
- City breakdown: {'Kitchener': 3, 'Cambridge': 1, 'Waterloo': 1}
- **ZERO in: North Dumfries, Wellesley, Wilmot, Woolwich**
- Rows:
  - **Ontario Home Health** — Lymphedema Management Devices — 116-1515 King St E, Cambridge N3H 3R6 — 519-624-7587 — adp@ontariohomehealth.ca
  - **Motion Kitchener** — Lymphedema Management Devices — 1362 Victoria St N, Kitchener N2B 3E2 — 855-358-0414 — DThomas@Motionspecialties.com
  - **National Home Health Care** — Lymphedema Management Devices — 148 Weber St E, Kitchener N2H 1C9 — 519-578-3188 — tracy@nationalhomehealthcare.ca
  - **The Nu Me Boutique** — Lymphedema Management Devices — unit 4, 815 Weber St. E., Kitchener N2H 1H5 — 519-571-9820 — faith@numeboutique.com
  - **Westmount Place Pharmacy** — Lymphedema Management Devices — unit D1, 50 Westmount Rd N, Waterloo N2L 2R5 — 519-886-7670 — pharmasave9724@gmail.com

### Teletypewriters (TTY) for deaf / speech-impaired
- CSV: `telecommunication_device_vendors_en_march_2026.csv` · **total rows province-wide: 33** · **Waterloo Region rows: 3**
- City breakdown: {'Kitchener': 2, 'Elmira': 1}
- **ZERO in: Cambridge, Waterloo, North Dumfries, Wellesley, Wilmot**
- Rows:
  - **Juliane C. Shantz Audiologist Inc.** — Telecommunication Device — unit 101, 69 Arthur St S, Elmira N3B 1X7 — 519-669-4425 — Juliane@earandhearingclinic.com
  - **Canadian Hearing Services** — Telecommunication Device — unit 120, 200 Ottawa St N, Kitchener N2H 3K5 — 519-744-6901 — SGreeff@chs.ca
  - **Juliane C. Shantz Audiologist Inc.** — Telecommunication Device — unit 629, 1187 Fisher-Hallman Rd, Building 600, 2nd Floor, Kitchener N2E 4H9 — 519-743-7000 — Juliane@earandhearingclinic.com

### Facial prosthetics (ocular, maxillofacial intra/extraoral)
- CSV: `ocular_maxillofacial_devices_vendors_en_march_2026.csv` · **total rows province-wide: 35** · **Waterloo Region rows: 2**
- City breakdown: {'Kitchener': 1, 'Cambridge': 1}
- **ZERO in: Waterloo, North Dumfries, Wellesley, Wilmot, Woolwich**
- Rows:
  - **Brett Ocular Prosthetics Inc.** — Ocular Prostheses — unit 202, 20 Hobson St, Cambridge N1S 2M6 — 519-434-0772 — info@brettocularprosthetics.com
  - **Kitchener Waterloo Prosthodontics** — Maxillofacial Intraoral — unit 101, 966 King Street West, Kitchener N2G 1G4 — 519-742-9661 — jonathanwong.dds@gmail.com; office@kwprosthodontics.ca

### Custom orthotic braces
- CSV: `orthotic_devices_vendors_en_march_2026.csv` · **total rows province-wide: 69** · **Waterloo Region rows: 2**
- City breakdown: {'Cambridge': 1, 'Kitchener': 1}
- **ZERO in: Waterloo, North Dumfries, Wellesley, Wilmot, Woolwich**
- Rows:
  - **Guelph Orthotics** — Orthotic Devices — unit 204, 1315 Bishop St. N, Cambridge N1R 6Z2 — 519-341-0303 — james@guelphorthotics.com
  - **Orthopedic Bracing Solutions Inc.** — Orthotic Devices — 1 - 386 Gage Ave., Kitchener N2M 5C9 — 519-748-4848 — fundingtricities@pbogroup.ca

### Limb prostheses (conventional)
- CSV: `limb_prostheses_conventional_vendors_en_march_2026.csv` · **total rows province-wide: 44** · **Waterloo Region rows: 1**
- City breakdown: {'Kitchener': 1}
- **ZERO in: Cambridge, Waterloo, North Dumfries, Wellesley, Wilmot, Woolwich**
- Rows:
  - **Prosthetic Ability Inc.** — Limb Prostheses (Conventional) — unit 1, 407 Gage Ave, Kitchener N2M 5E1 — 519-742-9622 — ProstheticAbility@bellnet.ca

### Limb prostheses (myoelectric / externally powered)
- CSV: `limb_prostheses_externally_powered_vendors_en_march_2026.csv` · **total rows province-wide: 32** · **Waterloo Region rows: 0**
- City breakdown: NONE
- **ZERO in: Cambridge, Kitchener, Waterloo, North Dumfries, Wellesley, Wilmot, Woolwich**


---

### The zero map, read across all 13 classes

| Municipality | Device classes with ≥1 vendor | Classes with ZERO |
|---|---|---|
| Kitchener | **12 of 13** | myoelectric/externally-powered limb prostheses (nearest: none in the region at all) |
| Cambridge | 8 of 13 | communication aids (AAC), cochlear speech processor, TTY, both limb-prosthetics classes |
| Waterloo (city) | 8 of 13 | facial prosthetics, custom orthotic braces, TTY, both limb-prosthetics classes |
| **Woolwich** (Elmira, St. Jacobs, Breslau…) | **3 of 13** — hearing aids (Elmira ×4), cochlear speech processor (Elmira), TTY (Elmira) | **10** |
| **Wilmot** (New Hamburg, Baden…) | **3 of 13** — hearing aids (New Hamburg ×3), cochlear speech processor (New Hamburg), mobility aids (New Hamburg) | **10** |
| **North Dumfries** (Ayr) | **2 of 13** — hearing aids (Ayr ×1), visual aids (Ayr ×1) | **11** |
| **Wellesley** (Wellesley village, St. Clements, Linwood, Hawkesville, Wallenstein, Crosshill, Bamberg) | **0 of 13** | **13 — NOT ONE ADP VENDOR OF ANY CLASS** |

**Region-wide zero:** *externally-powered (myoelectric) upper-limb prostheses* — **0 vendors in all seven municipalities**; the 32 province-wide rows are all elsewhere. Nearest by road: **Brantford (1 vendor, ~40 km from Cambridge)**, then Hamilton (2), London (3), Toronto (4). That is a whole-region gap, not just a rural one.

**The distance finding, stated plainly:** a Wellesley Township family has **no ADP vendor of any device class in
their township**. Nearest for every class is Waterloo city or Kitchener (~20–30 km from Linwood/Hawkesville).
Wellesley Township has **no fixed-route public transit at all** and North Dumfries has none either, so this is
a car-or-nothing trip. A Woolwich or Wilmot family can get hearing aids and a cochlear speech processor
locally (Elmira / New Hamburg) but must travel to Kitchener/Waterloo/Cambridge for a wheelchair, seating
assessment, oxygen, PAP therapy, lymphedema garments, orthotic braces, a prosthetic limb, visual aids, or an
AAC device.

### ADP AUTHORIZERS (the clinicians who assess/authorize) — the real answer

**One device class publishes its authorizers, and only one.** The `Device` column of the communication-aids
CSV splits into `Communication Aids (Clinics)` (43 rows province-wide) and
**`Communication Aids (Individual Authorizers)` (45 rows province-wide)**. Waterloo Region holds **3 of those
45 individual-authorizer rows** — Access Vision Communications (Waterloo), Grand River Hospital Communication
Technology Centre (Kitchener), KidsAbility (Waterloo) — the same three that appear as clinics.

For the **other 12 device classes there is no authorizer field and no authorizer register**: the `Device`
column carries only the device name (verified by enumerating every distinct `Device` value in all 13 CSVs —
no other file contains the string "Authorizer").

**Recorded verified absence:** *ADP authorizers outside the communication-aids class are administered
centrally by the ministry and there is no published local authorizer register for Waterloo Region.* The
ministry's own instruction to families is to be referred by a physician/nurse practitioner to a
registered ADP authorizer, and to find one through the vendor or the treating clinic — not from a list.
GRAIN: province-wide open-data register + ministry ADP pages. METHOD: full enumeration of all 13 CSVs'
schemas and `Device` value sets, plus targeted probing of ministry ADP pages. This is a REAL ANSWER,
not a blank.

**The ministry says so in its own words.** From `https://www.ontario.ca/page/mobility-aids`
(LOADED-OK, 200, 96,468 bytes, "Updated: July 10, 2025"), step 1 of "Apply for mobility aids":

> "Get examined by an occupational therapist or physiotherapist registered with the ADP. This will confirm
> that you need a mobility aid and determine which type best suits your needs. **Email us at adp@ontario.ca
> for a list of registered therapists in your area.**"

And from `https://www.ontario.ca/page/communication-aids` (LOADED-OK, 200, 100,901 bytes, "Updated: February
18, 2026"), step 1: *"If you need help finding a speech-language pathologist or occupational therapist,
email us at adp@ontario.ca."* First-time communication-aid applicants "must be examined by your family
doctor or a nurse practitioner", who "will refer you to a speech-language pathologist or occupational
therapist registered with the ADP."

**So the authorizer list exists but is issued on request by email, per area, not published.** That is the
concrete, actionable answer for a Waterloo caregiver: **email adp@ontario.ca and ask for the list of
ADP-registered therapists in Waterloo Region.** Ministry ADP contact (from
`https://www.ontario.ca/page/assistive-devices-program`, LOADED-OK, 98,775 bytes, footer "© King's Printer
for Ontario, 2012 – to 26", page "Updated: March 26, 2026"): **adp@ontario.ca · Tel 416-327-8804 ·
Toll-free 1-800-268-6021 · TTY 1-800-387-5559 · fax 416-327-8192 · Assistive Devices Program, 5700 Yonge
Street, 7th Floor, Toronto, ON M2M 4K5.**

## JOB 2 — ODSP offices serving Waterloo Region

**Source + method (this is the load-bearing bit):** `https://www.ontario.ca/page/social-assistance-office-locations`
302-redirects to **`http://www.officelocator.mcss.gov.on.ca/`** (LOADED-OK, 200, 47,571 bytes, real body —
footer reads "King's Printer for Ontario, 2012–2026"). The page is a **JS-only** front end (jQuery 1.4.3 +
Google Maps geocoder), so the visible HTML carries no office data. I read its inline JS, found the AJAX call
`jx.load("connector.aspx?lang=en_CA&q=" + _search, ...)`, and queried the **connector endpoint directly**:
`http://www.officelocator.mcss.gov.on.ca/connector.aspx?lang=en_CA&q=<place>` (LOADED-OK, returns an HTML
fragment with a leading result count and a `~` terminator). Every office block below is quoted from that
first-party response — not from a search snippet.

---

### ODSP — Kitchener Waterloo Local Office
- **What it is:** Ontario Disability Support Program local (field) office — the provincial delivery agent for ODSP income support and the Ontario Works→ODSP disability determination file.
- **Who runs it:** Ministry of Children, Community and Social Services (MCCSS), province of Ontario. Provincially delivered — no municipal role.
- **Which municipality:** Kitchener.
- **Catchment in the source's words:** the locator returns this office for `kitchener`, `waterloo`, `elmira`, `breslau`, `st jacobs`, `conestogo`, `maryhill`, `bloomingdale`, `floradale`, `west montrose`, `heidelberg`, `new hamburg`, `new dundee`, `petersburg`, `st agatha`, `hawkesville`, `linwood`, `wellesley`, `ayr`, `branchton`, and postal codes `N2H 1C3` (Kitchener), `N3A 1A1` (New Hamburg), `N0B 1M0`, `N0B 1N0`, `N0B 2M0`. **In practice: Kitchener, City of Waterloo, Woolwich, Wilmot, Wellesley, and most of North Dumfries.**
- **Disability hook:** ODSP itself — the office exists only to administer disability income support and employment supports. (Eligibility prose lives on the program row `prog_odsp`, not here.)
- **Ages:** 18+ (ODSP income support). Under-18s route to ACSD, below.
- **Cost:** free.
- **How to apply:** ODSP intake is **not walk-in-first**. Apply online at `ontario.ca` (the province's online social-assistance application), or by phone through the office's toll-free line, or in person at this address. The office line is the local number; **1-800-441-9820** is its toll-free equivalent.
- **URLs:** parent `https://www.ontario.ca/page/social-assistance-office-locations` — **LOADED-OK (302 → locator)**; child `http://www.officelocator.mcss.gov.on.ca/connector.aspx?lang=en_CA&q=kitchener` — **LOADED-OK**; the human-facing locator page itself is **JS-only**.
- **Contact:** **715 Fischer Hallman Rd., Unit 301, Kitchener, ON N2E 4E9** · **(519) 886-4700** · toll-free **1-800-441-9820** · **ODSP.Kitchener@ontario.ca** · Mailing address (province-wide central mail): **PO Box 3399 Stn Main, Markham, ON L3R 6J2**.
- **Currency evidence:** locator page footer "King's Printer for Ontario, 2012–2026"; retrieved live 2026-08-21.
- **Confidence:** **HIGH** — first-party ministry endpoint, exact street/suite/postal/phone/email returned verbatim, cross-checked from six independent query terms.
- **Already carried?** **NO.** `grep -i` over `data/local_resources.csv` finds exactly one ODSP office row — `loc_odsp_burlington_office` ("ODSP Office — Burlington (serving all of Halton)", `resource_type=intake_routing`, `geo=region`). There is **no Waterloo ODSP office row**. The Burlington row is the modelling precedent to copy.

### ODSP — Cambridge Local Office
- **What it is:** ODSP local (field) office.
- **Who runs it:** MCCSS.
- **Which municipality:** Cambridge.
- **Catchment in the source's words:** returned for `cambridge`, and for postal codes `N1R 8H6` (Galt), `N3C 1A1` (Hespeler), `N3H 1A1` (Preston), `N0B 1E0` (Ayr). **In practice: Cambridge (all three historic centres) and the Cambridge-facing part of North Dumfries.**
- **Ages / Cost / How to apply:** as above.
- **URLs:** `http://www.officelocator.mcss.gov.on.ca/connector.aspx?lang=en_CA&q=cambridge` — **LOADED-OK**.
- **Contact:** **73 Water St. N., 4th Floor, Suite 400, Cambridge, ON N1R 7L6** · **(519) 623-1230** · toll-free **1-888-214-0738** · **ODSP.Cambridge@ontario.ca** · Mailing: **PO Box 3399 Stn Main, Markham, ON L3R 6J2**.
- **Currency evidence:** as above; retrieved 2026-08-21.
- **Confidence:** **HIGH**, same basis.
- **Already carried?** **NO.**

### The North Dumfries / Ayr split — a real routing ambiguity, recorded as found
`q=ayr` and `q=n0b 1e0` (Ayr's postal code) return **BOTH** the Cambridge Local Office **and** the Kitchener
Waterloo Local Office. `q=n3h 1a1` (Preston) likewise returns both. **The locator does not resolve a single
ODSP office for Ayr / North Dumfries.** Do not assert one. The honest line for a caregiver is: *North Dumfries
residents are served by either the Cambridge or the Kitchener-Waterloo ODSP office depending on their exact
street address — call either and they will route you.*

### The Wallenstein anomaly — a Waterloo hamlet routed OUT OF THE REGION
`q=wallenstein` (a hamlet in **Wellesley Township, Region of Waterloo**) returns **neither** Waterloo office.
It returns **Guelph Local Office (ODSP), 1 Stone Road W., 1st Floor, Guelph, N1G 4Y2, (519) 822-7500,
TDD/TTY (519) 822-1561, toll-free 1-800-567-2953, Central Region 1 Intake: 1-833-750-0757,
ODSP.Guelph@ontario.ca** — and **Wellington County Social Services (OW), 129 Wyndham St. N., Guelph N1H 4E9**
for Ontario Works. This is a genuine cross-boundary routing quirk (Wallenstein sits on the Wellington County
line) and is exactly the kind of thing a locality-blind answer gets wrong. **Flagged, not resolved** — the
locator says Guelph; whether MCCSS actually administers Wallenstein files from Guelph, or the locator's
city→office table is simply coarse there, I could not settle from published sources.

### The N0B postal-code trap (record this — it affects four townships)
Searching the bare rural FSA `N0B` (`n0b 2s0` = St. Clements, `n0b 2j0` = Wellesley village) returns
**13 offices spanning four counties** — Brantford OW, Woodstock OW, Stratford OW, Cambridge OW, Waterloo OW,
Wellington County OW, plus multiple ODSP offices. N0B is an enormous rural FSA crossing Waterloo, Perth,
Oxford, Brant and Wellington. **A township resident who searches by postal code gets an unusable answer and
must search by full street address instead.** This is a live usability failure of the province's own tool.

### Ontario Works offices (Region of Waterloo as CMSM) — returned by the same endpoint, recorded in passing
- **Kitchener Office (OW)** — 20 Weber Street East, Kitchener, N2H 1C3 — 519-883-2101 / 1-855-575-4400
- **Waterloo Office (OW)** — 99 Regina Street South, Waterloo, N2J 2V6 — 519-883-2100 / 1-855-575-4400
- **Cambridge Branch (OW)** — 150 Main Street, Cambridge, N1R 8H6 — 519-740-5700 / 1-855-575-4400
(Region of Waterloo is the Consolidated Municipal Service Manager; per the CMSM/city split, the Region
delivers OW, childcare, housing. Handed to the municipal sub-agent — flagged here only because the same
first-party endpoint returned them.)

### ACSD regional office serving Waterloo Region — an incidental but useful find
Every Waterloo query also returns **"Central West (ACSD) Office — 6733 Mississauga Road, Suite 200,
Mississauga, ON L5N 6J5 — 905-567-7177."** Assistance for Children with Severe Disabilities for Waterloo
Region families is administered from **Mississauga**, ~80 km away, not locally. Worth carrying: families
routinely expect a local ACSD contact and there isn't one. (Overlaps sub-agent B's children's territory —
noted, not duplicated.)

### Verified absences — ODSP, with grain and method
- **No ODSP office in Woolwich, Wilmot, Wellesley or North Dumfries.** GRAIN: township. METHOD: exhaustive
  connector queries on every settlement name in all four townships (31 place strings tested); the endpoint
  never returned an office located in any of them. Township residents travel to **Kitchener (715 Fischer
  Hallman Rd.)** or **Cambridge (73 Water St. N.)**.
- **Travel is a real barrier, not a rhetorical one.** **Wellesley Township has no fixed-route public transit
  at all**, and **North Dumfries has none either** — GRT's fixed-route network does not serve them. A
  Wellesley or Ayr resident without a car cannot reach either ODSP office on scheduled transit. Woolwich has
  limited GRT service into Elmira/St. Jacobs/Breslau only.
- **No published office HOURS.** The MCCSS connector returns address, phone, email and mailing address, and
  **no hours field**. GRAIN: per-office. METHOD: read the full connector response payload for both offices.
  Ontario does not publish ODSP local-office hours through the locator. Recorded as an absence, not guessed.

## Log
(pending)


---

## JOB 1b — LOCAL ADP AUTHORIZERS: what IS published for Waterloo Region

Bounded hunt (2 WebSearch calls + direct URL probing). Four real results, one of them a valuable **empty** one.

### KidsAbility Centre for Child Development — Seating and Mobility Services (pediatric ADP authorizers)
- **What it is:** a children's treatment centre clinic whose occupational therapists are ADP-registered authorizers for seating and mobility. Assessment + prescription of supportive seating, specialized strollers, manual wheelchairs, power wheelchairs and scooters; also training, adjustments, and consults with PTs/orthopaedic surgeons.
- **Who runs it:** KidsAbility (the Region of Waterloo's children's treatment centre).
- **Which municipality:** sites in **Waterloo, Cambridge and Guelph** ("Our services are available at our Waterloo, Cambridge, and Guelph sites").
- **Catchment in the source's words:** *"Live in the Region of Waterloo, Guelph, or Wellington County."*
- **Disability hook (quoted):** *"Have a developmental or physical disability. Require a specialized seating and mobility system that includes a: Supportive seating system, Specialized stroller system, Manual wheelchair, Power wheelchair, and/or Scooter."*
- **Ages:** *"your child or youth (until they have completed high school)"* — so 0 to end of secondary school. Explicit hand-off at the top: *"Seating and Mobility Services for adult or young adults (those who have completed high school) contact the Assistive Devices Programs (ADP) for a list of ADP authorizers in your area."*
- **Cost:** no fee stated; ADP funds 75% of the device (100% if the family receives OW/ODSP/ACSD). *"Equipment repairs are the responsibility of the client and are arranged directly with the vendor. Seating and Mobility clinic is not involved with repairs."*
- **How to apply:** **referral must come from an Occupational Therapist** — *"New referrals to Seating & Mobility must be made by an Occupational Therapist. Please send to KidsAbility, Attention: Specialised CSA by fax at 519 886-7292."* Re-referral without a current OT/PT: call the Specialized CSA at **1-888-372-2259 ext. 1373**. Rental/loaner wheelchairs do **not** need the clinic.
- **URLs:** parent `https://www.kidsability.ca/programs-services/seating-and-mobility/` — **LOADED-OK** (200, 320,658 bytes, full prose read); child `https://www.kidsability.ca/wp-content/uploads/2026/02/Assistive-Devices-Vendor-List.pdf` — KidsAbility's own locally-curated ADP vendor list, **URL path is dated 2026/02** (not fetched — see open items).
- **Contact:** fax 519-886-7292 (referrals); 1-888-372-2259 ext. 1373. Waterloo site address per the ADP register: **500 Hallmark Dr., Waterloo N2K 3P5, 519-886-8886**.
- **Currency evidence:** the vendor-list PDF KidsAbility hosts sits under a `/2026/02/` upload path, i.e. refreshed February 2026.
- **Confidence:** **HIGH** for the service description and catchment (verbatim first-party prose).
- **Already carried?** **NO** — `grep -i kidsability data/local_resources.csv data/programs.csv` = 0 hits in both. KidsAbility is the Region of Waterloo's CTC and is completely absent from Layer 1. **This is the single biggest gap this sub-agent found.**

### Options Therapy — registered ADP authorizer (adults, private)
- **What it is:** private OT practice; *"At Options Therapy we are registered Assistive Devices Authorizers (ADP) and we are able to complete walker, wheelchair (manual & power), scooter and seating assessments. We are able to complete applications to the Government of Ontario and ODSP to access funding for your mobility devices as appropriate."*
- **Which municipality:** Waterloo. **Contact: 133 Weber St. N., Suite 3-303, Waterloo, ON N2J 3G9 · P (519) 589-4340 · F (519) 886-9962 · admin@optionstherapy.ca**
- **Cost:** not stated — private practice, assessment fee likely; **unsettled**.
- **URL:** `https://www.optionstherapy.ca/mobility-assessments` — **LOADED-OK** (200, 431,839 bytes, quoted above).
- **Currency evidence:** site footer reads **"© 2019 By Options Therapy"** — the page has not been re-dated in years. **Confidence MEDIUM** on that basis: the ADP-authorizer claim is first-party but stale-dated and unverifiable against the ministry (no public authorizer register to check it against).
- **Already carried?** **NO** (0 grep hits).

### Revive Occupational Therapy — private ADP mobility prescriber
- **What it is:** *"a private Occupational Therapy Service Provider for individuals with physical, mental, learning, and developmental disabilities… Through Ontario's Assistive Devices Program (ADP), we help eligible clients access financial assistance for essential mobility devices, including walkers, wheelchairs, and other supports."*
- **Catchment in the source's words:** *"Serving Hamilton, Brantford, Brant, Cambridge, Kitchener, Guelph, and MORE!"* — i.e. **Cambridge and Kitchener only** within Waterloo Region; the rural townships are not named.
- **Contact:** **(226) 552-8336**. Mobile/in-home practice — **no fixed clinic address published**.
- **URL:** `https://reviveoccupationaltherapy.ca/` — **LOADED-OK** (200, 219,605 bytes).
- **Currency evidence:** none dated on the page. **Confidence MEDIUM-LOW** — real content, real phone, but no address, no date, and a GoDaddy-hosted booking shell.
- **Already carried?** **NO**.

### Grand River Hospital — Communication Technology Centre (AAC clinic AND individual authorizer)
- From the ADP register itself (both `(Clinics)` and `(Individual Authorizers)` rows): **Grand River Hospital, 3570 King St E, PO Box 9056, Communication Technology Centre, Kitchener N2A 2W1 · 519-894-8360 · CTC@grhosp.on.ca**.
- **Confidence HIGH** (first-party ministry open data, March 2026 snapshot). **Already carried? NO** — 0 grep hits for "Grand River Hospital" in either CSV.
- Also **Access Vision Communications**, unit 11, 496 Albert St (Parkdale Plaza), Waterloo N2L 3V4 · 519-584-0268 · accessvision1995@gmail.com — clinic **and** individual authorizer. **Already carried? NO.**

### The Waterloo Wellington Healthline ADP-authorizer directory — PUBLISHED BUT EMPTY (a real finding)
`https://www.wwhealthline.ca/listServicesDetailed.aspx?id=11231` — **LOADED-OK** (200, 40,616 bytes) — is a
category page titled **"Assistive Devices Program (ADP) Authorizers for Mobility - Waterloo Wellington"**,
described as *"Authorizers assess people with disabilities that need government funding for mobility aids
such as walkers or wheelchairs. They are qualified healthcare professionals registered with the Ontario
Assistive Devices Program."* It offers sub-region filters that map almost exactly onto our geography —
**"Cambridge–North Dumfries"** and **"Kitchener–Waterloo–Wellesley–Wilmot–Woolwich"** (plus Guelph–Puslinch,
Wellington).

**Every one of those listings is empty.** The listing variant of the same topic,
`https://www.wwhealthline.ca/listServices.aspx?id=11231` (**LOADED-OK**, 200, 40,156 bytes), returns in so
many words:

> "We are sorry, but there are currently no service records for the category selected. Please try again later."

I confirmed this is a genuine zero, not a JS-render failure: the detailed pages contain **no results
repeater/panel at all** in the HTML (only nav chrome + the topic blurb), and the plain listing page renders
the site's own explicit no-records message. GRAIN: sub-region (both Waterloo sub-regions checked
individually). METHOD: three URL variants + HTML structure inspection; `printList.aspx?id=11231` is a real
404 (12,611-byte styled 404 page — noting the size because a fat 404 body is exactly the trap to fall for).
Footer: "© 2026, thehealthline.ca … Provided as a health and community service by Ontario Health atHome."

**So the honest summary for the authorizer question:** *there is no working published register of ADP
authorizers for Waterloo Region. The province issues the list per-area only on request by email to
adp@ontario.ca. The regional health directory has a category for exactly this and it holds zero records.
What a family can rely on locally: KidsAbility for children through high school; Grand River Hospital's
Communication Technology Centre and Access Vision for communication aids; and private OT practices
(Options Therapy, Revive) for adult mobility.*


---

## BONUS (unasked but load-bearing) — how a township family actually GETS to the vendor or the ODSP office

The travel barrier above isn't rhetorical, and the answer to it turns out to be two disability-specific
programs neither of which Layer 1 carries.

### Kiwanis Transit — specialized transit for Woolwich, Wellesley and Wilmot
- **What it is:** *"a specialized transit service providing reliable, safe and accessible transportation for eligible residents of Woolwich, Wellesley and Wilmot townships."* Door-to-door.
- **Who runs it:** Kiwanis Transit (independent non-profit), **contracted by Grand River Transit** — GRT's own page says *"Kiwanis Transit offers specialized transit service to Wellesley, Wilmot and Woolwich townships."*
- **Which municipality:** based in **Elmira (Woolwich)**; serves all three northern/western townships.
- **Catchment in the source's words:** *"eligible residents of Woolwich, Wellesley and Wilmot townships."*
- **Disability hook (quoted eligibility prose):** riders qualify if they are *"65 years of age or older (proof of age required) · CNIB registrant (proof of registration required) · Physically disabled · Developmentally disabled · Have a temporary disability that affects mobility."*
- **Ages:** no minimum stated. **A "Mobility Assessment Form" completed by a medical professional is required of "all applicants under the age of 65"** — so under-65 riders need clinical sign-off; 65+ can qualify on age alone.
- **Trip purposes covered (quoted):** *"Medical Visits · Appointments · Employment · Shopping · Visiting Friends and Family · Social Activities · School · Therapy Appointments."* (Note: this covers the trip to the ADP vendor and to the ODSP office.)
- **Cost:** effective **July 1, 2025** — cash one-way **$4.00** (exact change); adult tickets **$3.00**, strips of 5 for **$15.00**; adult monthly pass **$104.00**. Worth a monthly pass above ~8 trips/week or 32/month. GRT's **Affordable Transit Program** applies — the fares page points riders to GRT to enrol.
- **How to apply:** download and complete the **Eligible Rider Application Form**, plus the **Mobility Assessment Form** if under 65, and email `kiwanistransit@k-transit.com` or mail/drop to the Elmira office. Veterans over 65 get a **lifetime GRT pass** via a separate Veteran Pass Application.
- **URLs:** parent `https://www.k-transit.com/` — **LOADED-OK** (200, 121,284 bytes); children `https://www.k-transit.com/eligible-riders` — **LOADED-OK** (104,764 bytes) and `https://www.k-transit.com/fares` — **LOADED-OK** (94,230 bytes). Reached via the hyperlink in GRT's own page, **not** by guessing: my first guess `https://kiwanistransit.ca/` **failed to connect (curl exit 7, DNS/connect)** and I discarded it rather than record it.
- **Contact:** **13 Industrial Drive, Unit C, Elmira, ON N3B 2S1** · **519-669-4533** or **1-800-461-1355** · `info@k-transit.com` / `kiwanistransit@k-transit.com`. **Vehicle hours: Mon–Fri 6:00 a.m.–6:00 p.m., Sat & Sun 7:00 a.m.–5:00 p.m.** Office: Mon–Fri 8–5. *(Minor inconsistency on the site: the office-hours block in the page body says "Saturday 8:00 a.m. – 2:00 p.m." while the site footer says "Sat 9am – 3pm". Recorded as found; call to confirm.)*
- **Currency evidence:** fare table stamped **"EFFECTIVE July 1, 2025."**
- **Confidence:** **HIGH** — first-party site, corroborated by GRT's own page.
- **Already carried?** **NO** — `grep -i kiwanis` = 0 hits in both CSVs.

### GRT MobilityPLUS — North Dumfries
- **What it is:** *"MobilityPLUS provides specialized door-to-door service to residents of North Dumfries needing transportation to the North Dumfries and Cambridge areas."*
- **Who runs it:** Grand River Transit (Region of Waterloo).
- **Which municipality:** North Dumfries (Ayr).
- **Catchment in the source's words:** *"Either your pick-up or drop-off address must be a North Dumfries township address."* Destinations limited to *"the North Dumfries and Cambridge areas"* — **which means MobilityPLUS North Dumfries will NOT take an Ayr resident to Kitchener.** For the classes only Kitchener has (AAC, TTY, orthotic braces, limb prostheses, facial prosthetics), a North Dumfries rider is out of catchment.
- **Ages / Disability hook:** eligibility is the standard MobilityPLUS specialized-transit assessment (separate application form); the GRT page links "Learn about eligibility and complete the MobilityPLUS North Dumfries application form."
- **Hours:** *"Monday to Friday: 6 a.m. – 6 p.m. · Saturday: 7 a.m. – 5 p.m. · Sunday and statutory holidays: no service on these days."*
- **How to apply / book:** book or cancel by calling **519-744-2241**; booking hours Mon–Sat 7 a.m.–10:15 p.m., Sun 8:30 a.m.–10:15 p.m. *"Trips can be booked seven days in advance and must be booked at least one business day ahead of the trip."* Be ready at the accessible door at the start of a **30-minute pick-up window**. Subscription (standing) bookings available.
- **URLs:** `https://www.grt.ca/mobilityplus/specialized-transit-services-for-township-residents/` — **LOADED-OK** (200, 65,418 bytes). **Trap logged:** `https://www.grt.ca/en/rider-information/township-services.aspx` (the URL the search engine surfaced) is a **404 that returns a 53,342-byte page** carrying the full site nav and reading like a normal page — the body says *"Page Not Found … This is most likely because we've launched our new website."* Status-only or size-only verification would have recorded that as a live source.
- **Contact:** Grand River Transit, 250 Strasburg Rd, Kitchener, ON N2E 3M6 · 519-585-7555; booking line 519-744-2241.
- **Currency evidence:** site footer "© 2026 Grand River Transit".
- **Confidence:** **HIGH**.
- **Already carried?** **NO** — `grep -i "MobilityPLUS"` and `grep -i "Grand River Transit"` = 0 hits in both CSVs.

**And the forward-looking caveat, recorded so a future refresh catches it:** GRT has been funded to expand
township service — reporting indicates the Region of Waterloo received **$3.4M** to introduce or expand
transit in Woolwich, Wellesley, Wilmot and North Dumfries, with new routes/on-demand zones proposed **as
early as Fall 2026** (including a possible fixed route Ayr → Fairway Station / Conestoga College). **This is
from news reporting, not a first-party GRT service page — treat as a REFRESH TRIGGER, not as fact.** If it
lands, the "Wellesley has no fixed-route transit" line above goes stale.

---

## LOG — every query and URL, including the empty ones

### CKAN / open data (JOB 1)
| Call | Result |
|---|---|
| `package_search?q=assistive+devices&rows=50` | 12 packages; 9 are ADP vendor registries |
| `package_search?q=vendors&rows=100` | 34 packages — confirmed no 10th ADP vendor package |
| `package_search?q=assistive+devices+program&rows=100` | 87 packages — swept for missed classes |
| `package_search?q=ostomy` | **0 results — EMPTY.** No ostomy/enteral vendor registry is published, even though ontario.ca lists "enteral-feeding pumps and ostomy supplies" and "diabetic equipment and supplies" as ADP device categories. **Three ADP device categories have NO open-data vendor register at all: diabetes supplies, enteral/ostomy, and ventilator equipment.** Recorded as a verified absence in the register itself. |
| `package_search?q=insulin+pump` | 1 result (Diabetes Education Program) — not a vendor registry |
| `package_search?q=enteral` | 27 results, none relevant — EMPTY for the purpose |
| `package_search?q=pressure+modification` | 1 irrelevant result — EMPTY (the real dataset is `garments-pumps-and-braces-vendors`) |
| `package_show?id=<9 packages>` | 26 CSV resources = 13 EN + 13 FR; all `last_modified` 2026-03-25 |
| 13 × `curl --compressed -sSL` of the EN CSVs | all non-zero, all parsed as CSV, 4,908 data rows total |

### MCCSS office locator (JOB 2)
| URL | Result |
|---|---|
| `https://www.ontario.ca/locations/socialassistance` | **404** (27,508-byte body — another fat 404) |
| `https://www.ontario.ca/page/apply-ontario-disability-support-program` | **404** (27,515-byte body) |
| `https://www.ontario.ca/page/social-assistance-office-locations` | 200 → redirects to `officelocator.mcss.gov.on.ca` |
| `https://www.mcss.gov.on.ca/en/mcss/programs/social/odsp/contact/index.aspx` | 200 → redirects to `ontario.ca/page/ontario-disability-support-program` (the legacy MCSS path still resolves) |
| `http://www.officelocator.mcss.gov.on.ca/` | **LOADED-OK**, JS-only shell |
| `…/js/ajax.js`, `…/js/utility.js` | LOADED-OK; endpoint found in the page's own inline JS, not in these |
| `connector.aspx?lang=en_CA&q=…` × **43 distinct place strings** | see routing table above |
| `q=` **hespeler, preston, galt, north dumfries, woolwich, wilmot, winterbourne, crosshill, bamberg, haysville, mannheim, philipsburg, roseville, st. jacobs, baden, st. clements** | **NO MATCH — 16 EMPTY queries.** The locator's place table does not contain historic city names (Galt/Preston/Hespeler), township names as such, or ~10 of the smaller hamlets. Recorded because it is itself a usability finding: a family in Baden or St. Clements who types their own town name into the province's official office finder is told *"The information entered has resulted in no match."* |

### Ministry ADP pages
| URL | Result |
|---|---|
| `https://www.ontario.ca/page/assistive-devices-program` | **LOADED-OK**, 98,775 B, "Updated: March 26, 2026" |
| `https://www.ontario.ca/page/mobility-aids` | **LOADED-OK**, 96,468 B, "Updated: July 10, 2025" |
| `https://www.ontario.ca/page/communication-aids` | **LOADED-OK**, 100,901 B, "Updated: February 18, 2026" |
| `https://www.ontario.ca/page/hearing-aids-and-other-hearing-devices` | **404 — but returned a 92,179-byte body.** Guessed slug; discarded rather than quoted. Textbook instance of the "a 200/large body is not verification" trap, inverted. |
| `https://www.ontario.ca/page/ontario-disability-support-program` | **LOADED-OK**, 115,567 B; ODSP rate note "increased ODSP rates by 1.9% effective July 2026"; max $1,436/mo single (basic needs + shelter) |

### Local authorizer hunt
| URL | Result |
|---|---|
| `https://www.wwhealthline.ca/listServicesDetailed.aspx?id=11231` | LOADED-OK — topic page, **no records** |
| `…&region=CambridgeNorthDumfries` | LOADED-OK — **EMPTY** |
| `…&region=KitchenerWaterlooWellesleyWilmotWoolwich` | LOADED-OK — **EMPTY** |
| `https://www.wwhealthline.ca/listServices.aspx?id=11231` | LOADED-OK — explicit *"no service records for the category selected"* |
| `https://www.wwhealthline.ca/printList.aspx?id=11231` | **404** (12,611-byte styled 404) |
| `https://www.kidsability.ca/programs-services/seating-and-mobility/` | **LOADED-OK**, 320,658 B |
| `https://www.optionstherapy.ca/mobility-assessments` | **LOADED-OK**, 431,839 B |
| `https://reviveoccupationaltherapy.ca/` | **LOADED-OK**, 219,605 B |
| `https://kiwanistransit.ca/` | **FAILED TO CONNECT (curl exit 7)** — a domain I guessed from the org name. Discarded; correct URL taken from GRT's hyperlink. |
| `https://www.k-transit.com/` + `/eligible-riders` + `/fares` | **LOADED-OK** |
| `https://www.grt.ca/en/rider-information/township-services.aspx` | **404 with a 53,342-byte full-chrome body** |
| `https://www.grt.ca/mobilityplus/specialized-transit-services-for-township-residents/` | **LOADED-OK**, 65,418 B |

### Blocks encountered and how I got round them
- **No 403s, no Cloudflare interstitials, no bot-blocking on any host this run.** `curl --compressed` with a desktop Chrome UA was sufficient throughout; `r.jina.ai` was never needed.
- **The one real obstacle was JS-only rendering** (the MCCSS office locator). Got round it by reading the page's own inline JS, extracting `jx.load("connector.aspx?lang=en_CA&q=" + _search, …)`, and calling the AJAX endpoint directly — which turned a click-one-address-at-a-time tool into a 43-query catchment sweep.
- **The `wwhealthline` empty listing is a genuine zero, not a block** — proven by the site's own no-records message on the non-detailed variant plus the absence of any results container in the HTML.

### Verified absences, with grain and method
1. **Wellesley Township has ZERO ADP vendors of any of the 13 device classes.** GRAIN: township, all 7 settlements. METHOD: full local enumeration of 4,908 register rows against 7 Wellesley place names.
2. **No ADP vendor for myoelectric/externally-powered limb prostheses anywhere in Waterloo Region.** GRAIN: whole region. METHOD: full 32-row enumeration of that CSV's City column.
3. **No published ADP authorizer register for 12 of 13 device classes.** GRAIN: province. METHOD: enumerated every distinct `Device` value in all 13 CSVs; only communication aids splits Clinics vs Individual Authorizers.
4. **The Waterloo Wellington Healthline's own ADP-authorizer directory holds zero records**, for both Waterloo sub-regions. GRAIN: sub-region. METHOD: 3 URL variants + HTML structure inspection.
5. **No ADP vendor register published at all for three ADP device categories** (diabetes supplies, enteral/ostomy, ventilator equipment). GRAIN: province. METHOD: 6 CKAN keyword searches returning zero vendor packages.
6. **No ODSP office in any of the four townships.** GRAIN: township. METHOD: 31 settlement-name locator queries.
7. **ODSP local-office HOURS are not published.** GRAIN: per-office. METHOD: read the full connector payload for both offices — the schema has no hours field.
8. **Galt / Preston / Hespeler never appear as a City value in the ADP register**, so no Cambridge vendor row is hidden behind a historic name. GRAIN: string-level across all 4,908 rows.

### Repo grep — already carried?
Ran `grep -i` over `data/local_resources.csv` and `data/programs.csv` for: Home Sleep Care, InspiAIR, Mobility in Motion, Ontario Home Health, KidsAbility, Grand River Hospital, Access Vision, Amplifon, Options Therapy, Revive Occupational, MobilityPLUS, Kiwanis, Grand River Transit — **0 hits, every one.**

`prog_adp` (Assistive Devices Program, Ministry of Health, last_verified 2026-05-27) and `prog_odsp`
(MCCSS, last_verified 2026-08-05) both exist as **province-level program rows with `serves_municipalities`
EMPTY** — correct, since they're province-wide. **Catchment check on local rows:** the only ODSP office row
in Layer 1 is `loc_odsp_burlington_office` (`serves=Oakville|Burlington|Milton|Halton Hills`,
`geo=region`) — its filter correctly excludes Waterloo, so this is a genuine gap, not a mis-scoped row.
`loc_erinoakkids` and `loc_ctn_simcoe_york` show the CTC modelling pattern that **KidsAbility should follow**
(`resource_type=service_provider`, `geography_type=ctc_catchment`) — and KidsAbility's catchment
(*"Region of Waterloo, Guelph, or Wellington County"*) **crosses the region boundary into Wellington**, so
whoever writes the row must not clip it to Waterloo.

### What I could not settle
- **ODSP office hours** — not published anywhere first-party (see absence 7).
- **Whether Wallenstein (Wellesley Twp) is genuinely administered from ODSP Guelph** or whether the locator's city table is just coarse at the county line. The locator says Guelph; I found no second source.
- **Which ODSP office actually serves Ayr / North Dumfries** — the province's own tool returns both Cambridge and Kitchener-Waterloo.
- **Whether Options Therapy is still an active ADP authorizer** — its page is © 2019 and there is no public register to check it against.
- **KidsAbility's own ADP vendor-list PDF** (`/wp-content/uploads/2026/02/Assistive-Devices-Vendor-List.pdf`) — identified but not fetched; would be a useful cross-check against the March 2026 ministry register.
- **Kiwanis Transit Saturday office hours** — the site contradicts itself (8–2 in body, 9–3 in footer).

### Tool-call count
**43 tool calls** (39 Bash, 3 WebSearch, 1 ToolSearch). Within those Bash calls: ~90 distinct HTTP requests
(13 CSV downloads, 9 CKAN `package_show`, 6 CKAN searches, 43 office-locator connector queries, ~19 page
fetches).

### Search budget
**I did NOT run out of search.** I used **3 of my 20 permitted WebSearch calls.** Everything else was CKAN
API enumeration, direct URL probing, and reading a JS front end to find its own backend endpoint.
