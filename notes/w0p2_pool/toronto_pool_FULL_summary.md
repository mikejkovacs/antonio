# Toronto candidate register — CONSOLIDATED (`toronto_pool_FULL.csv`)

Completes the register the stopped session left at 198. **429 candidates**: the original 198 (ids and dispositions preserved) plus **231 new rows, T199–T429**, folding in the four families the PARTIAL never reached — `05_news` (155 extract records), `06_snowball` (66), `07_gapfill` (+ `07_sub_a`, `07_sub_b`) and `08_critic`.

**65 cross-family dedup merges** were made rather than new rows. Every merge appends the rediscovering modality to the `modality` column with `+` and appends the merged evidence and rationale in place — independent rediscovery is a confidence signal and is never destroyed. **81 of the 429 candidates are now carried by two or more modalities** — 72 of the original 198 (up from 36 — 59 of the 65 merges landed on 49 distinct original rows) and 9 of the 231 new rows.

## Counts by disposition

| disposition | n | of which new (T199+) |
|---|---:|---:|
| SHIP | 87 | 27 |
| NEEDS-VERIFICATION | 142 | 90 |
| DEPTH | 97 | 55 |
| OUT-OF-SCOPE | 67 | 43 |
| ABSENCE | 20 | 4 |
| PHONE | 4 | 1 |
| ALREADY-SHIPPED | 12 | 11 |
| **total** | **429** | **231** |

**Found by ≥2 modalities: 81 of 429.** (Originals: 72. New: 9.)

### Two things to read before trusting the SHIP column

**1. The eligibility-prose bar was applied to every new row, and it demoted a lot.** A record without quoted eligibility prose carries a `NO-ELIGIBILITY-PROSE` marker in its rationale and is capped at NEEDS-VERIFICATION. That rule alone moved **16 records the extracts proposed as SHIP** down to NEEDS-VERIFICATION — most of them corrections and rename/URL facts that are probably true but have no eligibility clause to test. The bar was NOT retro-applied to the original 198, whose dispositions are preserved by instruction; if it were, the original SHIP count would fall too.

**2. `ALREADY-SHIPPED` is scoped to what the repo can prove, not to the whole corrections file.** 12 candidates are marked ALREADY-SHIPPED. They match the seven row edits the dossier records as shipped in `9717b93` (Fair Pass · COHB · TPH dental · Rent Bank URL · property-tax relief · Lumenus rename · the Rygiel/Geneva respite-host error), the ODSP-ES encoding shipped in `1498e4e`, and the four "correction did NOT apply, our row was already right" resolutions (Welcome Policy amounts · TTC Support Person Card link rot · the Lumenus URL · the Christian Horizons→Karis rename).

⚠ **The rest of `00_orchestrator_corrections.md` is NOT shipped.** The task brief described that file as already-shipped corrections; the dossier and the git history say otherwise — corrections were shipped, new rows were not built, and a substantial part of that file is explicitly "real corrections … to APPLY (each still needs its own source read at build)". Those candidates are therefore carried at SHIP/DEPTH/NEEDS-VERIFICATION with the correction recorded, **not** marked ALREADY-SHIPPED. Marking them shipped would have been an unbacked claim of exactly the kind commit `be64d20` was written to correct. Named ones still to apply: Wheel-Trans fare media and Legacy re-registration · CDCP as primary payer · SSHA→TSSS · SPIDER→STAR · MyAccesstoHousingTO · the EX31.2 air-conditioner standardisation · TTC Support Person Card reciprocity · Community Bus route 403 rename.

## The SHIP list, grouped into build clusters (87)

### municipal discretionary menu — 8

- `T132` **Cooling Devices / free portable air conditioner (TESS)** — 03_cmsm+08_critic
- `T134` **Emergency dental for adults (TESS, administered by Accerta)** — 03_cmsm
- `T135` **Special Diet Allowance (Toronto local administration)** — 03_cmsm
- `T136` **Ontario Works Guide Dog Benefit (Toronto)** — 03_cmsm
- `T137` **Extended Health Benefit / Extended Employment Health Benefit (Toronto)** — 03_cmsm
- `T139` **Funeral and Burial assistance (TESS)** — 03_cmsm
- `T144` **TESS Dentures benefit - named amounts** — 03_cmsm
- `T145` **TESS Medical Transportation benefit** — 03_cmsm+08_critic

### municipal programmes — 15

- `T002` **Homemakers and Nurses Services (City of Toronto)** — 01_municipal+03_cmsm+05_news
- `T003` **Every Child Belongs (Special Needs Resourcing in licensed child care)** — 01_municipal+03_cmsm
- `T025` **Toronto Paramedic Services - Community Paramedicine Program** — 01_municipal
- `T026` **Complex Care Cases / Emergency Information Sheet (Toronto Paramedic Services)** — 01_municipal
- `T033` **On-Street Accessible Parking Space designation (City of Toronto)** — 01_municipal
- `T034` **Toronto municipal accessible-parking exemptions (Municipal Code Ch. 903)** — 01_municipal
- `T046` **Toronto Public Library - Home Library Service (HLS)** — 01_municipal
- `T047` **Toronto Public Library - Talking Books Status and CELA registration** — 01_municipal
- `T048` **Toronto Public Library - Persons with Disabilities Status** — 01_municipal
- `T050` **Toronto Public Library - Sensory Room (S. Walter Stewart branch)** — 01_municipal
- `T051` **Toronto Public Library - adaptive workstations and assistive equipment at branches** — 01_municipal
- `T143` **Toronto Child Care Fee Subsidy - the extra-support-need exemption** — 03_cmsm
- `T151` **TCHC Accessibility Program (Toronto Community Housing)** — 03_cmsm
- `T225` **City of Toronto Home Healthcare Waste collection + certified dialysis-waste exemption** — 05_news
- `T242` **MyAccesstoHousingTO — widening to Affordable Rental homes Q3 2026 + "live independently" clause** — 05_news

### DSO / agency providers — 47

- `T081` **Cota** — 02_211index+05_news+06_snowball+07_gapfill
- `T082` **PACE Independent Living** — 02_211index
- `T083` **Variety Village** — 02_211index+06_snowball
- `T084` **Strides Toronto - Autism and Developmental Services** — 02_211index+04_provlocal+05_news+07_gapfill
- `T086` **Canadian Helen Keller Centre** — 02_211index
- `T088` **South Asian Autism Awareness Centre (SAAAC)** — 02_211index+04_provlocal+05_news
- `T089` **SMILE Canada - Support Services** — 02_211index
- `T090` **Community Access Learning Centre (CALC)** — 02_211index
- `T091` **DANI (Developing And Nurturing Independence)** — 02_211index
- `T092` **Learning Disabilities Association of Toronto District (LDATD)** — 02_211index+04_provlocal+07_gapfill
- `T096` **March of Dimes Canada - Community Support Services (Toronto)** — 02_211index+04_provlocal
- `T098` **P4P Planning Network (Partners for Planning)** — 02_211index+07_gapfill
- `T100` **Aphasia Institute** — 02_211index
- `T101` **Speech and Stuttering Institute** — 02_211index+04_provlocal
- `T102` **The Hanen Centre** — 02_211index+04_provlocal+07_gapfill
- `T104` **Ontario Track3 Adaptive Sports Association** — 02_211index
- `T105` **Wheel Dance** — 02_211index
- `T120` **ARCH Disability Law Centre** — 02_211index+04_provlocal+06_snowball
- `T121` **Brain Injury Society of Toronto (BIST)** — 02_211index+06_snowball
- `T126` **Surrey Place - FASD Clinic** — 02_211index
- `T170` **Macaulay Centres for Children** — 04_provlocal+07_gapfill
- `T171` **The George Hull Centre for Children and Families** — 04_provlocal+07_gapfill
- `T172` **Toronto Autism Services Network** — 04_provlocal+05_news
- `T176` **Strides Toronto - MCCSS-designated Lead Agency for Infant, Child & Youth Mental Health (Toronto)** — 04_provlocal
- `T181` **Accessible Employment Services (Spinal Cord Injury Ontario)** — 04_provlocal
- `T182` **Epilepsy Toronto - Epilepsy Employment Services** — 04_provlocal+06_snowball
- `T187` **JVS Toronto - Disability Employment & Inclusion programs** — 04_provlocal+06_snowball+07_gapfill
- `T190` **HALCO - HIV & AIDS Legal Clinic Ontario** — 04_provlocal
- `T268` **Safer Steps My Way: Community Outreach for Drug and Alcohol Use (Surrey Place)** — 05_news
- `T270` **Family Service Toronto — "Pathways to Counselling – Youth"** — 05_news
- `T324` **Cota — Adult Protective Service Worker (APSW)** — 06_snowball
- `T326` **WoodGreen Community Services** — 06_snowball
- `T327` **WoodGreen — Services for Adults with Developmental Disabilities (APSW + Supported Independent Living)** — 06_snowball
- `T332` **Centre for Independent Living in Toronto (CILT)** — 06_snowball
- `T333` **Direct Funding Program (self-managed attendant services, delivered by CILT)** — 06_snowball
- `T336` **JVS Toronto — Get Ready To Work** — 06_snowball
- `T337` **JVS Toronto — Specialized Employment Services (ODSP)** — 06_snowball
- `T338` **JVS Toronto — ASD Job Readiness Project** — 06_snowball
- `T339` **JVS Toronto — RiseAbility Pre-Employment & Skills Development** — 06_snowball+07_gapfill
- `T340` **JVS Toronto — Al Green Resource Centre** — 06_snowball
- `T341` **JVS Toronto — Developing Work Connections** — 06_snowball
- `T346` **Bob Rumball — Adult Developmental Services (Deaf adults)** — 06_snowball
- `T350` **Variety Village Membership Subsidy** — 06_snowball+07_gapfill
- `T356` **Epilepsy Toronto — SeizeABILITY!** — 06_snowball
- `T387` **CARD - Community Association for Riding for the Disabled** — 07_gapfill
- `T389` **Common Ground Co-operative** — 07_gapfill
- `T393` **Harmony Place Support Services** — 07_gapfill

### hospital-guide benefit rows — 3

- `T380` **SickKids Family Legal Health Program (PBLO at SickKids medical-legal partnership)** — 07_gapfill
- `T381` **SickKids ABILITY Program** — 07_gapfill
- `T382` **CAMH Adult Neurodevelopmental Services (ANS)** — 07_gapfill

### mental-health cluster, in scope — 7

- `T031` **Habitat Services Subsidy Program (Mental Health Program Services of Metropolitan Toronto)** — 01_municipal+02_211index+03_cmsm
- `T032` **The Access Point (coordinated access for mental health and addictions supportive housing)** — 01_municipal+02_211index+03_cmsm+04_provlocal+06_snowball
- `T035` **Toronto Community Crisis Service (TCCS)** — 01_municipal+05_news
- `T085` **Salvation Army - Broadview Village** — 02_211index+05_news+07_gapfill
- `T323` **Cota — Dual Diagnosis Case Management** — 06_snowball
- `T325` **Cota — Supportive Housing** — 06_snowball
- `T342` **JVS Toronto — Youth: Community Choices for Success** — 06_snowball

### transit / AIS operational depth — 1

- `T007` **Wheel-Trans Travel Training (TTC)** — 01_municipal+05_news

### other — 6

- `T160` **CORRECTION: OW initial eligibility moved to the Province (Centralized Intake, May 2025)** — 03_cmsm
- `T161` **CORRECTION: two live City pages still misroute families to the dead Toronto Renovates program** — 03_cmsm
- `T177` **Ontario Health atHome - Toronto is split across FOUR branches** — 04_provlocal
- `T178` **ODSP - the seven Toronto local offices with complete postal-code routing** — 04_provlocal
- `T193` **Toronto ADP-designated AAC clinics (six, with mandates)** — 04_provlocal
- `T195` **Ontario Home and Vehicle Modification Program (HVMP) - Toronto access** — 04_provlocal+05_news

## Every ABSENCE, with its method (20)

**`T001` Toronto Renovates Homeowners Program (DISCONTINUED)**

- modality: `01_municipal+03_cmsm+04_provlocal+05_news+08_critic`
- method: Four independent legs: a live 301 off the programme URL · a Wayback CDX timeline (200 through 2023-06-14 → 302 at 2024-02-04 → 301 from 2024-09-27) · the successor page (mod. 2026-03-23) enumerating homeowner supports with no repair programme · the City 311 KB wording. **Critic §1.2 re-labelled the evidence:** the 311 article is DELETED, not JS-blocked, so "not expected to be reactivated" ships as a DATED ARCHIVAL statement, never a live City quote.

**`T070` ABSENCE: City of Toronto sidewalk snow clearing for seniors and people with disabilities**

- modality: `01_municipal+03_cmsm+05_news`
- method: Source-stated: the City page (mod. 2026-07-16) says residents "including seniors and persons with disabilities" get sidewalk clearing "without the need for a separate assistance program". Rediscovered independently by 03_cmsm and 05_news; ~98% of sidewalks cleared citywide.

**`T071` ABSENCE: Toronto windrow (driveway-end) clearing is universal, not disability-gated**

- modality: `01_municipal`
- method: City winter-maintenance page read directly — windrow clearing is universal, not disability-gated.

**`T072` ABSENCE: City of Toronto yard/lawn assistance program**

- modality: `01_municipal+03_cmsm`
- method: City site enumeration; no yard/lawn assistance programme published. ⚠ **In tension with `T288`**, a 311 KB article titled "Private Property Maintenance for Seniors or Disabled Persons" surfaced by 05_news. Do not close this absence until that article is opened.

**`T073` ABSENCE: Toronto has no program named Residential Care Subsidy, Domiciliary Hostel or standalone Personal Needs Allowance**

- modality: `01_municipal+03_cmsm`
- method: Positive enumeration of Toronto's social-assistance benefit menu — no Residential Care Subsidy, Domiciliary Hostel or standalone Personal Needs Allowance under any name.

**`T074` ABSENCE: Green P (Toronto Parking Authority) gives permit holders no free or discounted off-street parking**

- modality: `01_municipal`
- method: Toronto Parking Authority / Green P published terms read directly — accessible-permit holders get no free or discounted off-street parking.

**`T075` ABSENCE: no Toronto Paramedic Services Vulnerable Persons or Special Needs registry**

- modality: `01_municipal`
- method: Toronto Paramedic Services site enumeration — no Vulnerable Persons or Special Needs registry. (The Toronto POLICE Vulnerable Persons Registry does exist and is `T038`, rediscovered by 06_snowball.)

**`T076` ABSENCE: the City runs no medical-alert or check-in subscription service of its own**

- modality: `01_municipal`
- method: City service enumeration — the City runs no medical-alert or check-in subscription of its own.

**`T077` ABSENCE: no Toronto Public Health Peer Nutrition Program currently published**

- modality: `01_municipal`
- method: Toronto Public Health programme enumeration — no Peer Nutrition Program currently published.

**`T078` ABSENCE: no TPH at-home or mobile immunization service for medically fragile or homebound people**

- modality: `01_municipal`
- method: TPH programme enumeration — no at-home or mobile immunization service for medically fragile or homebound people.

**`T079` ABSENCE: no public-facing family page for Healthy Babies Healthy Children**

- modality: `01_municipal+04_provlocal`
- method: Site search across toronto.ca — Healthy Babies Healthy Children has no public-facing family page (the programme itself is real; see `T056`).

**`T080` ABSENCE: TPL publishes no booking procedure, cost or contact for branch assistive equipment**

- modality: `01_municipal`
- method: TPL branch-page enumeration — the equipment exists (`T051`) but no booking procedure, cost or contact is published anywhere.

**`T157` ABSENCE: 'Housing Access & Support Services' does not exist**

- modality: `03_cmsm`
- method: Named-entity search — "Housing Access & Support Services" does not exist as a Toronto body; the name appears to be a conflation.

**`T162` ABSENCE: no published Special Services Items directive on toronto.ca**

- modality: `03_cmsm`
- method: toronto.ca directive index enumeration — the Special Services Items category is administered but no directive is published.

**`T163` ABSENCE: no general disability or accessibility priority on Toronto's RGI waiting list**

- modality: `03_cmsm`
- method: RGI priority-rules enumeration — Toronto's waiting list carries no general disability or accessibility priority.

**`T164` ABSENCE: Toronto Shelter & Support Services has no disability-specific service line**

- modality: `03_cmsm`
- method: TSSS service-line enumeration — no disability-specific service line.

**`T226` Garbage bin-size fee — no medical or disability volume exemption**

- modality: `05_news`
- method: City solid-waste fee schedule read directly — the bin-size fee has NO medical or disability volume exemption. (Separate from the dialysis-waste exemption, which DOES exist and is `T225`.)

**`T246` RespiteServices.com / SupportYourWay.ca — ceased 2025-04-01, Toronto has NO successor host**

- modality: `05_news+06_snowball+07_gapfill+08_critic`
- method: **The strongest absence in the sweep, and browser-verified at the primary source.** respiteservices.com ceased 2025-04-01 when Geneva Centre gave up the owner-host role; the closure notice names 16–17 surviving REGIONAL HOST AGENCIES AND TORONTO IS NOT AMONG THEM. supportyourway.ca is the same platform (adjacent IPs 74.208.236.157 / .163) and fails TLS even in a real browser. Rediscovered by 05_news, 06_snowball, 07_gapfill and confirmed by 08_critic in a browser. **Phrasing requirement:** the notice says "alternative solutions are being explored" — ship as "no successor host as of 2026-08" WITH a refresh trigger, not as a permanent state.

**`T256` Toronto community legal clinics — NO mergers, closures or renames in the 2024-08→2026-08 window**

- modality: `05_news`
- method: A null worth money: all six carried Toronto community legal clinics still have live Legal Aid Ontario clinic pages AND live own sites (12 URLs checked 2026-08-18). No merger, rename or closure in the 2024-08→2026-08 window. Carries three URL corrections for our shipped rows.

**`T392` ABSENCE: Goodwill (Toronto) - defunct since January 2016**

- modality: `07_gapfill`
- method: **Wayback CDX dated to the week** — 20160117 HTTP 200 (last live capture) → 20160121 HTTP 302 → all captures 302 through 2016-04 → 20160712 a NamesPro parked "for sale" page; goodwill.on.ca now DNS-fails outright. An agency dead for TEN YEARS was still on the DSO Toronto region list this sweep recovered — that is the currency caveat on the whole 2021 list, made concrete.

### Two things that are NOT filed as absences, deliberately

- **Muki Baum (`T396`) and Participation House Toronto (`T398`)** — dead/parked domains on DSO-listed agencies. Sub-agent B left both open. A dead domain is a signal, not a verdict, and no Wayback timeline was run to date either the way Goodwill's was. Both sit at NEEDS-VERIFICATION.
- **The four zero-coverage categories (`T425`)** — Indigenous-specific services, the francophone axis, EarlyON specialized developmental streams, and the fee-for-service DS agency MyMaps layer. An unswept surface is a silence, not a verified absence (runbook v1.9). Filed at NEEDS-VERIFICATION so the convergence claim can be read honestly: the sweep converged on the surfaces it swept.

## Where the 65 merges landed

| target row | modalities merged in |
|---|---|
| `T001` Toronto Renovates Homeowners Program (DISCONTINUED) | 05_news, 08_critic |
| `T002` Homemakers and Nurses Services (City of Toronto) | 05_news |
| `T007` Wheel-Trans Travel Training (TTC) | 05_news |
| `T008` Front or Side Door Garbage Collection (assisted waste collection | 05_news, 08_critic |
| `T009` TTC Please Offer Me a Seat program | 05_news |
| `T018` TTC Community Bus (routes 400-406) | 05_news |
| `T019` Emergency Energy Fund (EEF) - City of Toronto | 05_news |
| `T023` Toxic Taxi (free household hazardous waste pickup) | 05_news |
| `T032` The Access Point (coordinated access for mental health and addic | 06_snowball |
| `T035` Toronto Community Crisis Service (TCCS) | 05_news |
| `T037` Eviction Prevention in the Community (EPIC) | 05_news |
| `T038` Toronto Police Service - Vulnerable Persons Registry (VPR) | 06_snowball |
| `T042` Accessibility Fund Program for Taxicab Owners and Vehicle-For-Hi | 05_news |
| `T066` Toronto Public Health Seniors Dental / OSDCP | 05_news |
| `T070` ABSENCE: City of Toronto sidewalk snow clearing for seniors and  | 05_news |
| `T081` Cota | 05_news, 06_snowball, 07_gapfill |
| `T083` Variety Village | 06_snowball |
| `T084` Strides Toronto - Autism and Developmental Services | 05_news, 07_gapfill |
| `T085` Salvation Army - Broadview Village | 05_news, 07_gapfill |
| `T088` South Asian Autism Awareness Centre (SAAAC) | 05_news |
| `T092` Learning Disabilities Association of Toronto District (LDATD) | 07_gapfill |
| `T095` SurexCARE | 07_gapfill |
| `T098` P4P Planning Network (Partners for Planning) | 07_gapfill |
| `T102` The Hanen Centre | 07_gapfill |
| `T103` Toronto Preschool Speech and Language Services (TPSLS) | 08_critic |
| `T120` ARCH Disability Law Centre | 06_snowball |
| `T121` Brain Injury Society of Toronto (BIST) | 06_snowball |
| `T130` CORRECTION: OPSEU strike advisory on Toronto developmental servi | 05_news, 07_gapfill |
| `T132` Cooling Devices / free portable air conditioner (TESS) | 08_critic |
| `T133` TESS medical items menu - caps, frequencies and named exclusions | 05_news |
| `T141` Neighbourhood Information Post (Emergency Energy Fund delivery a | 05_news |
| `T145` TESS Medical Transportation benefit | 08_critic |
| `T147` Supportive Housing Program for Seniors (City of Toronto) | 05_news |
| `T149` Housing Stabilization Fund - annual maximums and coverage | 05_news |
| `T150` Hardship Fund - the three-group eligibility rule | 05_news |
| `T159` CORRECTION: Toronto OW employment services moved from TESS to Em | 05_news |
| `T167` CURRENCY WARNING: several TESS directives quoted in this sweep a | 08_critic |
| `T168` Surrey Place - MCCSS lead-agency designation for Preschool Speec | 05_news |
| `T169` Preschool Speech & Language Program - the seven designated Toron | 07_gapfill |
| `T170` Macaulay Centres for Children | 07_gapfill |
| `T171` The George Hull Centre for Children and Families | 07_gapfill |
| `T172` Toronto Autism Services Network | 05_news |
| `T175` Passport - Family Service Toronto is the SOLE designated Passpor | 05_news |
| `T180` OPEN CORRECTION: 'ODSP Employment Supports is retired' does NOT  | 08_critic |
| `T182` Epilepsy Toronto - Epilepsy Employment Services | 06_snowball |
| `T186` Community Living Toronto - Employment Services | 05_news |
| `T187` JVS Toronto - Disability Employment & Inclusion programs | 06_snowball, 07_gapfill |
| `T188` Corbrook - employment services | 05_news |
| `T195` Ontario Home and Vehicle Modification Program (HVMP) - Toronto a | 05_news |
| `T246` RespiteServices.com / SupportYourWay.ca — ceased 2025-04-01, Tor | 06_snowball, 07_gapfill, 08_critic |
| `T339` JVS Toronto — RiseAbility Pre-Employment & Skills Development | 07_gapfill |
| `T344` Bob Rumball Canadian Centre of Excellence for the Deaf / Bob Rum | 07_gapfill |
| `T350` Variety Village Membership Subsidy | 07_gapfill |
