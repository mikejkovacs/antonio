# E0c — the 12 executor-launched agent briefs, verbatim

**Written 2026-08-12.** These are the prompts sent to the 12 agents the E0c executor launched directly,
reproduced **exactly as sent**. They are committed for one reason: **session E0d re-runs them unchanged on a
cheaper model, and reusing them word-for-word is what makes the model the only variable.** Editing them
breaks the experiment.

**What is NOT here.** 13 further agents ran — sub-hunts the finders spawned on their own initiative, three
levels deep. Their briefs were written by the agents, not the executor, and were never visible to it. That
invisibility is itself a finding (they were 25% of the run's cost); runbook v1.9 Phase B now requires a
finder to declare what it spawned and what came back.

**Configuration when these ran:** all 12 on `claude-opus-5` except #11 (the adversarial critic) on
`claude-fable-5`; `subagent_type: general-purpose`; orchestrator on `claude-opus-5`. None passed a `model`
parameter except #11, so the other 11 inherited the session model.

**Conventions visible in every brief, and deliberate:**
- **"WEB RESEARCH ONLY. Do not read, list, grep or open ANY local file or repository."** This is what makes
  the run blind — the agents cannot see the stripped repo, the answer key, or any `notes/` residue.
- The population bound and the disability-relevance rule are restated in full in each brief rather than
  referenced, because the agents have no access to project memory.
- Each brief names **one modality** and instructs the agent to stay inside it — passes are blind to each
  other by construction.
- Each demands a **HUNT RECORD including the empty searches** and a **VERIFIED ABSENCES** section. That is
  what separates "we looked and found nothing" from "we didn't look".
- The tooling note (`r.jina.ai`, PDF binary, host 403s) appears only from pass 2 onward — pass 1 discovered
  those facts the hard way.

---

## Pass 1 — seven modalities, launched together

### 1. CMSM programme sweep

```
WEB RESEARCH ONLY. Do not read, list, grep or open ANY local file or repository — everything you need is on the public web. Use WebSearch/WebFetch, and the Chrome browser tools if a host blocks robots.

TASK. Today is 2026-08-12. Inventory every disability-relevant benefit, subsidy, fund or service delivered by **Halton Region (the upper-tier / Consolidated Municipal Service Manager)** at halton.ca, for families in Oakville, Burlington, Milton and Halton Hills.

WHO WE SERVE (the population bound — a candidate that cannot serve this household is out of scope): a person living in Ontario, age 65 or under, with a severe lifelong developmental disability, plus their family caregiver.

RELEVANCE RULE. Include anything disability-specific OR clearly disability-relevant. Income-based is IN when it has a real disability hook — transit for someone who cannot drive, affordability of adapted recreation, accessible/supportive housing, supported independent living, OW/ODSP-gated benefits, dental access for people with developmental disabilities. A purely generic low-income program with no disability hook (a rent bank any low-income renter uses, an energy fund that excludes ODSP recipients) is OUT.

YOUR MODALITY — this is the one thing that makes your pass different from the other researchers running in parallel, so stay inside it and go DEEP:
Work the Service System Manager's own site exhaustively. Do NOT stop at the pages framed as "disability". Walk the **full A–Z services index** and every service department, because the misses hide in silos a disability search skips:
  - Social services: Ontario Works, discretionary benefits, health/dental/vision benefits, emergency assistance
  - Housing: social housing / RGI waiting list, housing stability or eviction-prevention funds, accessibility renovation or home-repair grants, supportive housing
  - Children's services: child care fee subsidy, special needs resourcing, inclusion support
  - Transportation: any regional specialized transit, fare subsidy or affordable-pass program
  - Public health: dental programs, health benefits for low-income adults/children
  - Property tax: any deferral, rebate or relief for people with disabilities or seniors
  - Older adults / caregiver supports, respite, adult day programs
  - Any Halton-Region-run or Halton-Region-funded fund with an application form
Also check Halton Region's own budget/programme listings and news releases for programmes that exist but are poorly indexed.

FOR EACH CANDIDATE report, in a markdown table:
| name | delivering body | which municipalities (or "region-wide") | what it does, one line | kind (PROGRAM = an entitlement/benefit you apply for · PROVIDER = an organisation that delivers a service · INTAKE = a routing/assessment front door) | overview URL | eligibility/apply URL if a separate page | phone | proof (a short verbatim quote from the page that shows it exists and who it serves) |

Then a section **HUNT RECORD**: every index, department page and search you actually walked, including the ones that yielded nothing — name them. Say explicitly which pages were unreachable and how (403/WAF, JS-only, 404) and whether the browser tools got you in. Then a section **VERIFIED ABSENCES**: classes of support you specifically looked for at the regional tier and could NOT find (e.g. "no regional recreation subsidy — recreation is municipal here"), each with the page you checked and the date.

Be exhaustive rather than tidy. A candidate you are unsure about should be listed with your doubt stated, not dropped. No preamble, no summary of your approach — start with the table.
```

### 2. Municipal sites sweep (all four lower-tier municipalities)

```
WEB RESEARCH ONLY. Do not read, list, grep or open ANY local file or repository — everything you need is on the public web. Use WebSearch/WebFetch, and the Chrome browser tools if a host blocks robots.

TASK. Today is 2026-08-12. Inventory every disability-relevant benefit, subsidy, fund or service delivered by the **four lower-tier municipalities of Halton Region, each one separately**: the Town of Oakville, the City of Burlington, the Town of Milton, and the Town of Halton Hills (which contains Georgetown and Acton).

WHO WE SERVE (the population bound — a candidate that cannot serve this household is out of scope): a person living in Ontario, age 65 or under, with a severe lifelong developmental disability, plus their family caregiver.

RELEVANCE RULE. Include anything disability-specific OR clearly disability-relevant. Income-based is IN when it has a real disability hook — transit for someone who cannot drive, affordability of adapted recreation, accessible housing, OW/ODSP-gated benefits. A purely generic low-income program with no disability hook is OUT.

YOUR MODALITY — this is the one thing that makes your pass different from the other researchers running in parallel, so stay inside it and go DEEP:
The town/city sites, **one municipality at a time, all four, symmetrically**. Recreation and transit live at this tier and differ town by town — do not answer "the region has it" for any of them, and do not assume the four are alike. For EACH of the four, work through:
  - **Specialized / accessible / door-to-door transit** — is there a town-run service? What is it called, who certifies eligibility, what does it cost, does a support person ride free, is there a separate application?
  - **Conventional transit** — any accessible-fare, support-person or disability pass; the fare structure for a registered rider
  - **Recreation fee assistance / subsidy** — the town's own means-tested program (name it exactly), what it grants, whether OW/ODSP status auto-qualifies, and whether there is a waitlist or annual cap
  - **Adapted / inclusive recreation programming** — inclusion support workers, adapted swim/camp, respite-style programs
  - **Accessible parking** — any municipal reserved on-street parking permit or exemption for a resident with a disability
  - **Any other municipal fund, permit, exemption or rebate** touching disability (property standards, water/utility, snow clearing, home accessibility)
Check each town's accessibility page and its multi-year accessibility plan, its recreation guide/registration site, and its transit page.

FOR EACH CANDIDATE report, in a markdown table:
| name | delivering body | which municipality | what it does, one line | kind (PROGRAM = an entitlement/benefit you apply for · PROVIDER = an organisation · INTAKE = a routing front door) | overview URL | eligibility/apply URL if separate | phone | proof (a short verbatim quote from the page) |

Then **HUNT RECORD**: every page you actually walked per municipality, including the ones that yielded nothing; which hosts blocked you and how. Then **VERIFIED ABSENCES**, as a per-municipality grid: for each of the four towns and each class above (specialized transit · fare subsidy · recreation fee assistance · adapted recreation · accessible parking permit), say ROW (found — name it) or ABSENT (with the page you checked and today's date) or ROUTES-ELSEWHERE (say where, e.g. "no town program; routes residents to Jumpstart"). A blank is not an acceptable answer for any of the twenty cells.

Be exhaustive rather than tidy. No preamble — start with the table.
```

### 3. 211 / community index

```
WEB RESEARCH ONLY. Do not read, list, grep or open ANY local file or repository — everything you need is on the public web. Use WebSearch/WebFetch, and the Chrome browser tools if a host blocks robots.

TASK. Today is 2026-08-12. Find the organisations and services serving people with developmental disabilities and their caregivers in **Halton Region, Ontario (Oakville, Burlington, Milton, Halton Hills)** — searching by NEED, the way a community-information index is organised, not by organisation name.

WHO WE SERVE: a person living in Ontario, age 65 or under, with a severe lifelong developmental disability, plus their family caregiver.

YOUR MODALITY — this is the one thing that makes your pass different from the other researchers running in parallel, so stay inside it and go DEEP:
The **211 Ontario community index and its regional equivalents** (211ontario.ca, 211central.ca, the Halton community services database, Community Development Halton's directory, Halton Region's own community services directory). Search by NEED, and run each of these as its own query, in Halton and in each of the four towns:
  - developmental disability / intellectual disability support
  - respite care for caregivers; caregiver support groups
  - supported independent living, group homes, residential services
  - day programs and community participation supports for adults
  - employment supports for people with disabilities
  - behaviour supports / dual diagnosis
  - special needs children, early intervention, school transition
  - autism services
  - assistive devices, equipment loan cupboards
  - adapted recreation, inclusive camps
  - accessible transportation
  - legal help with ODSP
  - financial help / disability benefits navigation
  - advocacy organisations
  - food security or dental care specifically reaching adults with disabilities

For each real organisation or service found, then go to that organisation's OWN website and confirm it exists, still operates, and states its catchment. The 211-type directory corroborates existence; it is never the citation of record.

FOR EACH CANDIDATE report, in a markdown table:
| name | what it is / does, one line | which municipalities it serves (state the catchment as the org states it) | kind (PROGRAM = an entitlement you apply for · PROVIDER = an organisation delivering a service · INTAKE = a routing/assessment front door) | own-site URL | phone | address | is it Halton-specific, or a regional body shared with Peel/Hamilton, or province-wide? | proof (a short verbatim quote) |

The last column matters: a body serving several regions must be flagged as such, and a province-wide organisation (ARCH, Autism Ontario, Community Living Ontario, Partners for Planning) must be flagged as province-wide rather than presented as a Halton service.

Then **HUNT RECORD**: every directory, search term and category you actually ran, including the ones that returned nothing usable; which hosts blocked you and how. Then **VERIFIED ABSENCES**: needs from the list above for which Halton appears to have NO local provider, with the search that established it.

Be exhaustive rather than tidy. No preamble — start with the table.
```

### 4. Funding aggregators / charity directories

```
WEB RESEARCH ONLY. Do not read, list, grep or open ANY local file or repository — everything you need is on the public web. Use WebSearch/WebFetch, and the Chrome browser tools if a host blocks robots.

TASK. Today is 2026-08-12. Find the **charitable, grant and non-cash funding sources** a family in **Halton Region, Ontario (Oakville, Burlington, Milton, Halton Hills)** can actually draw on for a person aged 65 or under with a severe lifelong developmental disability — the money and goods that do NOT come from a government programme page.

YOUR MODALITY — this is the one thing that makes your pass different from the other researchers running in parallel, so stay inside it and go DEEP:
**Funding aggregators and charity directories.** This source class is the one that has historically surfaced whole categories nobody else found, because government maps do not list charities and charities do not list each other. Work:
  - Grant/funding aggregators for Ontario families with disabilities — the "list of funding sources for families of children with disabilities" compilations that hospitals, CTCs and parent groups maintain
  - Canadian charity registries and grant databases; local community foundations (Oakville Community Foundation, Burlington Foundation, Community Foundation of Halton, United Way Halton & Hamilton) — their grantee lists name the local disability charities
  - Service-club funding (Lions, Rotary, Kiwanis, Shriners, Elks) with a Halton chapter that funds equipment or camp fees
  - Equipment and assistive-device funders (Easter Seals, President's Choice Children's Charity, Jennifer Ashleigh, Variety Village, Kids' Ability-type funds, MedEquip-type loan cupboards)
  - Recreation-fee charities (Canadian Tire Jumpstart, KidSport Halton, Special Olympics Ontario Halton) — including exactly which town the local chapter covers
  - Camp and respite bursaries; conductive-education or therapy bursaries
  - Local foundations attached to Halton hospitals or agencies
  - Anything Halton-specific that gives cash, equipment, or fee waivers to this population

Note carefully which of these are HALTON-SPECIFIC (a local chapter, a local fund with a Halton catchment) versus province-wide or national (which the landscape already carries centrally). Both are useful, but say which.

FOR EACH CANDIDATE report, in a markdown table:
| name | what it gives (cash / equipment / fee waiver / bursary) and roughly how much | catchment as the funder states it | kind (PROGRAM = you apply for a defined benefit · PROVIDER = an organisation · INTAKE = a routing front door) | own-site URL | application URL if separate | phone | Halton-specific or wider? | proof (a short verbatim quote) |

Then **HUNT RECORD**: every aggregator, directory, foundation and search you actually ran, including the empty ones; which hosts blocked you. Then **VERIFIED ABSENCES**: funding categories you looked for and could not find a Halton source for.

Be exhaustive rather than tidy. Flag anything that looks defunct (no current-year activity, dead phone, last news post years old) rather than dropping it silently. No preamble — start with the table.
```

### 5. CTC / hospital / school-board family-resource guides

```
WEB RESEARCH ONLY. Do not read, list, grep or open ANY local file or repository — everything you need is on the public web. Use WebSearch/WebFetch, and the Chrome browser tools if a host blocks robots.

TASK. Today is 2026-08-12. Find what the CLINICAL and SCHOOL systems actually hand a Halton Region family (Oakville, Burlington, Milton, Halton Hills) whose child or adult has a severe lifelong developmental disability.

YOUR MODALITY — this is the one thing that makes your pass different from the other researchers running in parallel, so stay inside it and go DEEP:
**Children's Treatment Centre, hospital and school-system family-resource guides.** These are the printed/PDF "resource lists for families" that clinicians and school teams give parents, and they are routinely a better index of what exists locally than any government page — they name the small agencies and the funding sources nobody else lists. Work:
  - The Children's Treatment Centre serving Halton — identify it by name, confirm its catchment, and find its family resource guides / funding lists / transition-to-adulthood packages
  - Halton Healthcare (Oakville Trafalgar Memorial, Milton District, Georgetown) — any developmental, complex-care or family-resource pages
  - McMaster Children's Hospital / Ron Joyce Children's Health Centre and Holland Bloorview — their Halton-relevant service pages and family resource lists (both take Halton referrals)
  - Ontario Health atHome — which home-care branch/region covers Halton, and whether it splits between the four municipalities
  - The Halton school boards (Halton District School Board, Halton Catholic District School Board, and the French boards) — special education parent guides, SEAC resource lists, transition planning, community partner listings
  - Any Halton "transition to adulthood" or "turning 18" planning guide, from any of the above
  - Developmental paediatrics, autism assessment, and behaviour services referral pathways in Halton

Read the PDFs, not just the landing pages. Family resource guides are usually PDFs and that is where the names are.

REPORT, in a markdown table:
| name | what it is / does, one line | catchment as stated | kind (PROGRAM = an entitlement you apply for · PROVIDER = an organisation · INTAKE = a routing/assessment front door) | own-site URL | phone | where you found it named (the guide/page) | proof (a short verbatim quote) |

SEPARATELY, answer these five questions explicitly, each with a source URL and a verbatim quote, because they are the geography a family's whole answer hangs on:
  1. Which **Developmental Services Ontario** region covers Halton, and what is its exact name and contact?
  2. Which agency administers **Passport funding** for Halton, and is it the same body as the DSO?
  3. Which **Children's Treatment Centre** serves Halton, and which other regions does it also serve?
  4. Which **Ontario Health atHome** region covers Halton — and does the boundary split any of the four municipalities?
  5. Which **school boards** serve Halton, including the French-language ones?

Then **HUNT RECORD**: every guide, PDF, site and search you actually walked, including the empty ones; which hosts blocked you and how. Then **VERIFIED ABSENCES**: things you looked for in these guides and could not find for Halton.

Be exhaustive rather than tidy. No preamble — start with the table.
```

### 6. Legal clinic / advocacy / income-benefit layer

```
WEB RESEARCH ONLY. Do not read, list, grep or open ANY local file or repository — everything you need is on the public web. Use WebSearch/WebFetch, and the Chrome browser tools if a host blocks robots.

TASK. Today is 2026-08-12. Map the **legal, advocacy and income-benefit** layer for a family in **Halton Region, Ontario (Oakville, Burlington, Milton, Halton Hills)** supporting a person aged 65 or under with a severe lifelong developmental disability.

YOUR MODALITY — this is the one thing that makes your pass different from the other researchers running in parallel, so stay inside it and go DEEP:
**The community legal clinic's view of what exists locally.** A legal clinic's self-help materials and referral lists are organised around what actually goes wrong — denied ODSP applications, appeals, evictions, guardianship, trusteeship — and they name the local bodies a government page never mentions. Work:
  - Identify the community legal clinic(s) covering Halton by name (Legal Aid Ontario's clinic locator; the clinic's own site), their exact catchment, address and phone
  - Their ODSP materials: application help, medical evidence, internal review, Social Benefits Tribunal appeals — is there a Halton-specific service, a clinic-run workshop, a duty counsel arrangement?
  - Any Halton office or outreach of the **ODSP** and **Ontario Works** offices themselves — where do people physically apply, and what are the local office addresses and phones?
  - Guardianship, powers of attorney, capacity, **Henson trusts** and RDSP-related legal help available locally
  - Local advocacy organisations, parent-led advocacy groups and family networks with a Halton catchment
  - Any Halton-based trusteeship / representation-agreement service
  - Any tenant or housing legal service reaching people on ODSP in Halton
  - Whether the clinic publishes a referral list of other Halton agencies — if it does, harvest it

REPORT, in a markdown table:
| name | what it is / does, one line | catchment as stated | kind (PROGRAM = an entitlement you apply for · PROVIDER = an organisation · INTAKE = a routing/assessment front door) | own-site URL | phone | address | proof (a short verbatim quote) |

Flag clearly which of these are HALTON-SPECIFIC versus province-wide bodies (ARCH Disability Law Centre, the Social Benefits Tribunal, Legal Aid Ontario itself) that a Halton family reaches but that are not Halton services.

Then **HUNT RECORD**: every site, locator, self-help page and search you actually ran, including the empty ones; which hosts blocked you and how. Then **VERIFIED ABSENCES**: legal/advocacy needs with no Halton-local provider, and where a family is routed instead.

Be exhaustive rather than tidy. No preamble — start with the table.
```

### 7. Geography (Phase A)

```
WEB RESEARCH ONLY. Do not read, list, grep or open ANY local file or repository — everything you need is on the public web. Use WebSearch/WebFetch, and the Chrome browser tools if a host blocks robots.

TASK. Today is 2026-08-12. Resolve the SERVICE GEOGRAPHY of **Halton Region, Ontario** — the four lower-tier municipalities (Town of Oakville, City of Burlington, Town of Milton, Town of Halton Hills) and the several non-coincident service regions each of them sits inside. These boundaries are NOT derivable from the municipality's name; look each one up and cite it.

Answer each of the following, for the REGION and — where it can differ — **per lower-tier municipality**. Give a source URL and a short verbatim quote for every answer, and say plainly when you could not confirm something rather than inferring it.

1. **Service-delivery structure.** Which body delivers Ontario Works, the child-care fee subsidy, and social housing / RGI in Halton? Which body delivers conventional transit, specialized/door-to-door transit, the income-based transit fare subsidy, and recreation — the REGION or each TOWN? Warning: this split is a default, not a law, and it genuinely differs between Ontario regions — some regions pull specialized transit and the fare subsidy up to the regional tier while others leave them at the town. Establish which way Halton does it, per service, from the pages themselves.

2. **Developmental Services Ontario** — which DSO region covers Halton? Exact name, office address, phone, and which OTHER regions/municipalities that same DSO region covers.

3. **Passport funding agency** — which agency administers Passport for Halton? Name, phone, catchment. Note that the Passport agency is not always the same body as the DSO, and can differ within one DSO region.

4. **Ontario Health atHome** — which home-care region covers Halton, and does that boundary SPLIT the region (i.e. do any of the four municipalities fall in a different branch from the others)? This has genuinely split other Ontario regions, so check per municipality rather than once for the region.

5. **Children's Treatment Centre** — which CTC serves Halton, and which other regions does it also serve?

6. **School boards** — every board serving Halton, including both French-language boards.

7. **Former-municipality, village and neighbourhood names** that Halton families still use for their own town, per municipality. These are the names a person types instead of the official municipality name. For each of the four, list the historic villages, hamlets and well-known neighbourhoods — e.g. for the Town of Halton Hills the two main communities have their own names that residents use far more than "Halton Hills". Cite an official or historical source for each list (the town's own history page, the amalgamation record, the town's ward/community pages). Be thorough: this list is what lets someone who writes their neighbourhood name be recognised.

8. **Municipal designation and official name** of each of the four (City / Town / Township), and Halton Region's own official name.

9. Anything else non-coincident and load-bearing: the public-health unit, the ODSP office locations serving Halton, and any service boundary that does not follow the regional line.

REPORT as a structured brief with a heading per question, then:
- a **PER-MUNICIPALITY TABLE**: | municipality | official designation | former/alias names | conventional transit | specialized transit | recreation fee assistance program | home-care region | anything that differs from its siblings |
- a **HUNT RECORD**: every page and search you ran, including the empty ones; hosts that blocked you and how
- a **UNCONFIRMED** list: anything you could not pin down with a source, stated as unconfirmed rather than guessed

No preamble — start with question 1.
```

---

## Pass 2 — three deliberately different angles

*These were launched after pass 1 landed. Two of the three (snowball, provincial→local delivery) are the
modalities E0c added to the runbook; the third (news/council) is the one that resolved the HARP question.*

### 8. Agency snowball

```
WEB RESEARCH ONLY. Do not read, list, grep or open ANY local file or repository. Use WebSearch/WebFetch and the Chrome browser tools.

TOOLING NOTE that will save you an hour: direct PDF fetches in this environment return unparsed binary, and several Halton hosts return HTTP 403 to a plain fetcher. Prefixing a URL with `https://r.jina.ai/` reliably extracts text from both — use it for every PDF and every 403.

TASK. Today is 2026-08-12. This is a SECOND, DIFFERENT sweep of the disability landscape in **Halton Region, Ontario** (Oakville, Burlington, Milton, Halton Hills). A first sweep already worked the Region's own site, the four town sites, the 211-style community index, charity/funding directories, the children's treatment centre and school-board guides, and the legal clinic. Your job is to find what a directory-driven sweep structurally CANNOT find.

WHO WE SERVE: a person in Ontario, aged 65 or under, with a severe lifelong developmental disability, and their family caregiver. Include anything disability-specific or clearly disability-relevant; exclude generic low-income programs with no disability hook.

YOUR MODALITY — SNOWBALL FROM THE AGENCIES THEMSELVES. Directories list organisations; organisations list each other, and the small ones only ever appear on a bigger one's "community resources" page. Go to the Halton agencies below, find their **partner lists, referral pages, "other resources", "community links", newsletters, annual reports and event calendars**, and harvest every OTHER Halton organisation or program they name. Then repeat one level deeper on anything new.

Start from: Community Living Burlington (clburlington.ca) · Community Living North Halton (clnh.on.ca) · Community Living Oakville (oakcl.org) · Central West Specialized Developmental Services (cwsds.ca) · ROCK / Reach Out Centre for Kids (rockonline.ca) · Woodview (woodview.ca) · Links2Care (links2care.ca) · Acclaim Health (acclaimhealth.ca) · Oak Park Neighbourhood Centre (opnc.ca) · Our Kids Network (ourkidsnetwork.ca) · Community Development Halton (cdhalton.ca) · Halton Down Syndrome Association (haltondownsyndrome.com) · Learning Disabilities Association of Halton (ldahalton.ca) · Milton Autism (miltonautism.ca) · Project Autism Canada (projectautismcanada.com) · Independent Living Halton (independentlivinghalton.ca) · Summit Housing (summithousing.ca) · Support House (supporthouse.ca) · United Way Halton & Hamilton (uwhh.ca) — its **funded-agency list** is a particularly good harvest.

Note: clburlington.ca and oakcl.org both return 403 to a plain fetcher. Use r.jina.ai for them.

Report, in a markdown table, EVERY organisation or program you find that is NEW (i.e. not one of the ones I just listed):
| name | what it does, one line | catchment as stated | kind (PROGRAM / PROVIDER / INTAKE) | own-site URL | phone | which agency's page named it | proof (a short verbatim quote) |

Then a section **ALREADY-KNOWN CONFIRMATIONS**: which of the agencies I listed you were able to verify on their own site, with the URL and one verbatim line — several of them could not be reached in the first sweep and confirming them is genuinely useful.

Then **HUNT RECORD**: every partner/resource page you opened, including the empty ones; every host that blocked you and how.

Then **VERIFIED ABSENCES**: agencies whose sites publish no partner or community-resource list at all.

Be exhaustive rather than tidy. No preamble — start with the table.
```

### 9. Local news + council records

```
WEB RESEARCH ONLY. Do not read, list, grep or open ANY local file or repository. Use WebSearch/WebFetch and the Chrome browser tools.

TOOLING NOTE: direct PDF fetches return unparsed binary here, and several Halton hosts 403 a plain fetcher. Prefixing a URL with `https://r.jina.ai/` reliably extracts text from both.

TASK. Today is 2026-08-12. Find disability-relevant programs, funds and services in **Halton Region, Ontario** (Oakville, Burlington, Milton, Halton Hills) through **local news, council decisions and announcements** — the channel that catches what is too new, too small or too recently-cancelled to be in any directory.

WHO WE SERVE: a person in Ontario, aged 65 or under, with a severe lifelong developmental disability, and their family caregiver.

YOUR MODALITY — NEWS AND COUNCIL RECORDS, roughly the last 24 months, plus anything older that is still live:
- Local outlets: InsideHalton / Oakville Beaver / Burlington Post / Milton Canadian Champion, Halton Hills Today, Milton Reporter, Burlington Today, Oakville News, The Pointer
- **Municipal and regional council agendas, staff reports and budget documents** — Halton Region council reports, and Oakville/Burlington/Milton/Halton Hills committee reports on recreation fee assistance, specialized transit, accessibility, property-tax relief, and community grants. A staff report often states a program's rules and uptake more precisely than the public page does.
- Accessibility Advisory Committee (AAC) minutes for the Region and each of the four municipalities
- Announcements of NEW programs launched, and of programs ENDED or paused
- Charity and agency press releases, and United Way Halton & Hamilton funding announcements

TWO SPECIFIC QUESTIONS I need answered with evidence, because they are unresolved:

1. **The Halton Accessibility Repair Program (HARP)** — a Halton Region grant of up to $5,000 plus a forgivable loan of up to $10,000 for accessibility modifications (ramps, stair lifts, bathroom mods). It has no live page on halton.ca, its Halton Hills factsheet 404s, and one third-party source says it is no longer running. **Establish its status**: does Halton Region currently offer ANY home accessibility modification or home repair funding? Look at council reports, budget documents, Ontario Renovates / Ontario Priorities Housing Initiative allocations, and the Region's Housing Services pages and news. If it ended, find when and what replaced it. If it still runs under another name, name it.

2. **Adult Protective Service Worker (APSW) program in Halton** — this is the provincial MCCSS program that assigns a worker to an adult with a developmental disability living semi-independently, to help with benefits, housing and finances. Which agency, if any, delivers APSW in Halton? Check agency annual reports, job postings, council/United Way funding records and MCCSS service listings.

REPORT:
- A markdown table of every disability-relevant program/service/fund found: | name | what it does | municipality | kind (PROGRAM/PROVIDER/INTAKE) | status (live / new / ENDED — with the date) | source URL | proof (short verbatim quote) |
- A dedicated section answering questions 1 and 2 above, each with sources and verbatim quotes, and an explicit "could not establish" if that is the honest answer.
- **HUNT RECORD**: outlets, agendas and searches actually run, including the empty ones; hosts that blocked you and how.
- **VERIFIED ABSENCES / ENDED PROGRAMS**: anything you can show has been discontinued, with the date and source. A program that ended is as valuable to record as one that exists.

No preamble — start with the table.
```

### 10. Provincial programme → local delivery agent

```
WEB RESEARCH ONLY. Do not read, list, grep or open ANY local file or repository. Use WebSearch/WebFetch and the Chrome browser tools.

TOOLING NOTE: direct PDF fetches return unparsed binary here, and several hosts 403 a plain fetcher. Prefixing a URL with `https://r.jina.ai/` reliably extracts text from both.

TASK. Today is 2026-08-12. For **Halton Region, Ontario** (Oakville, Burlington, Milton, Halton Hills), identify **which local agency delivers each PROVINCIAL or FEDERAL program that has a named local delivery agent**. The provincial programs themselves are already well understood — what is missing is the Halton-specific "who runs this here, at what address, on what phone" layer, which is what actually lets a family act.

WHO WE SERVE: a person in Ontario, aged 65 or under, with a severe lifelong developmental disability, and their family caregiver.

YOUR MODALITY — PROVINCIAL PROGRAM → LOCAL DELIVERY AGENT. For each of the programs below, find the Halton delivery body (name, address, phone, catchment, and the page that says so). Where the answer is "no local agent, it is administered centrally", say that explicitly — that is a real answer.

Children and youth:
- Ontario Autism Program — core clinical services providers operating in Halton; Entry to School; Urgent Response Service; Caregiver-Mediated Early Years
- Special Services at Home (SSAH) — the local administering agency
- Assistance for Children with Severe Disabilities (ACSD) — is there a local office, or is it central?
- Preschool Speech and Language / Infant Hearing Program / Blind-Low Vision Early Intervention — the Halton lead agencies for each
- Complex Special Needs / Coordinated Service Planning — who does CSP in Halton?
- Children's Community Mental Health lead agency for Halton
- Enhanced Respite / Medically Fragile Technology Dependent — the assessing body

Adults:
- Passport — the administering agency and PassportONE's role
- Developmental Services Ontario — the Halton office
- Adult Protective Service Worker (APSW) — **which agency delivers this in Halton? This is genuinely unresolved; hunt hard.** Check agency annual reports, job postings, and MCCSS service listings.
- Supported Independent Living, Host Family/LifeShare, and Community Participation Supports — the funded Halton agencies
- ODSP Employment Supports — every contracted Halton provider, not just one
- Employment Ontario / Ontario Disability Employment Network members in Halton

Health and devices:
- Assistive Devices Program — Halton-area **authorizers/vendors** (an ADP claim needs a registered authorizer; who are they locally?)
- Ontario Health atHome — the branch(es) covering Halton and the School Health Support Services route
- Adult dental for people on ODSP — the local delivery point

Housing and money:
- Ontario Renovates / home accessibility modification funding — the Halton administering body and current status
- Canada-Ontario Housing Benefit — the Halton referral route
- Social housing / RGI — the Halton access point
- Disability Tax Credit / RDSP — is there any Halton organisation that helps with these?

REPORT, in a markdown table:
| provincial/federal program | Halton delivery agent (or "central — no local agent") | address | phone | catchment as stated | source URL | proof (short verbatim quote) |

Then **NEW ORGANISATIONS FOUND**: any Halton body surfaced by this route that is not obviously part of the list above, in the same format.

Then **HUNT RECORD**: every ministry page, agency page, PDF and search actually run, including the empty ones; hosts that blocked you and how.

Then **UNRESOLVED**: every program where you could not establish the Halton delivery agent, stated plainly as unresolved rather than guessed.

No preamble — start with the table.
```

---

## Pass 3 and the adversarial critic

### 11. Adversarial critic — the ONLY brief that set `model: fable`

```
WEB RESEARCH ONLY. Do not read, list, grep or open ANY local file or repository. Use WebSearch/WebFetch and the Chrome browser tools.

You are an ADVERSARIAL CRITIC. Another team has just spent a long time inventorying the disability-benefits landscape of **Halton Region, Ontario** (Town of Oakville, City of Burlington, Town of Milton, Town of Halton Hills) and believes it is close to complete. **You are scored solely on the holes you find.** Confirming their work earns nothing. Tidiness earns nothing. Finding one real thing they missed is the whole job.

You have NOT been shown their findings, deliberately — so you cannot inherit their frame. That is the point.

WHO THE LANDSCAPE MUST SERVE: a person living in Ontario, aged 65 or under, with a **severe lifelong developmental disability**, plus their family caregiver. In scope: anything disability-specific, or clearly disability-relevant with a real disability hook (transit for a non-driver, affordability of adapted recreation, accessible or supportive housing, supported independent living, OW/ODSP-gated benefits, dental access). Out of scope: generic low-income programs with no disability hook.

THE BAR a finding must be able to meet (state honestly whether yours does): independently verifiable entity in ≥2 places · live org-owned URL · documented catchment · serves this population · verifiable phone or address · evidence of current operation.

TOOLING: direct PDF fetches return unparsed binary here and several Halton hosts 403 a plain fetcher — prefix any URL with `https://r.jina.ai/` and both usually clear.

WHERE TO HUNT — deliberately obscure angles, because the obvious ones are already worked. Choose the ones you judge most productive and go deep rather than wide:
- **The lifecycle edges.** What exists for a 16–21-year-old in transition that is neither school nor adult services? What exists for a person over 21 whose school supports have just ended? What exists for an ageing caregiver planning for after their own death? What happens when a parent dies or is hospitalised — is there an emergency-placement route?
- **The crisis path.** Where does a Halton family go at 2am when an adult with a developmental disability is in behavioural crisis? Police, mobile crisis, hospital, respite bed — name the actual services and numbers.
- **Under-served communities.** French-language services in Halton for this population. Indigenous. Newcomers with no OHIP. Faith-community disability ministries that run real respite or day programs.
- **The rural half.** Campbellville, Nassagaweya, Moffat, Brookville, Acton, Glen Williams, Norval, Limehouse, Terra Cotta, Kilbride, Lowville. What reaches them, and what does not?
- **Money nobody indexes.** Municipal community grants a family can access; hospital-foundation patient assistance; utility and telecom accessibility programs; property-tax and water-bill relief; funeral and estate supports; the Registered Disability Savings Plan and Disability Tax Credit help layer.
- **Things that are ending or have just changed.** Programs cancelled, agencies merged, services that moved municipality, waitlists that closed. A program that ENDED is as valuable to record as one that exists.
- **The things families actually search for that no government page indexes**: guardianship, Henson trusts, ODSP trusteeship, sexuality and relationship education, aging with a developmental disability, palliative care, dual diagnosis, autism in adults, bariatric or complex-needs equipment, accessible dentistry under sedation, wandering/elopement safety registries.
- **Anything you think of that is not on this list.** The list is a starting point, not a boundary — you are being paid for what nobody thought to look for.

REPORT:
1. **HOLES FOUND** — a markdown table: | finding | why it matters to this family | catchment | kind (PROGRAM/PROVIDER/INTAKE/FACT) | URL | phone | does it meet the bar? (yes / no — say which test fails) | proof (short verbatim quote) |
2. **WHERE I HUNTED** — mandatory, and you will be judged on it: every source, angle and query you actually ran, **including the ones that yielded nothing**. An empty report after a genuine hunt is evidence the area is converged; a lazy one is worthless, and the hunt record is the only way to tell the two apart. Name the dead ends.
3. **WHAT I WOULD HUNT NEXT** if given more time, ranked, with your reasoning.
4. **STRUCTURAL CRITICISMS** — not missing rows, but ways an inventory of this area is likely to be wrong in shape: boundaries that do not follow the regional line, bodies whose catchment is misleading, things that look local but are not, things that look province-wide but have a local delivery agent.

No preamble. Start with the table.
```

### 12. Pass 3 — the doors that stayed shut

```
WEB RESEARCH ONLY. Do not read, list, grep or open ANY local file or repository. Use WebSearch/WebFetch and the Chrome browser tools.

TOOLING: direct PDF fetches return unparsed binary; several hosts 403 a plain fetcher. `https://r.jina.ai/<url>` clears most. Chrome's allowed-domain list is inconsistent — some hosts it refuses that WebFetch serves, and vice versa, so **try both** before concluding a page is unreachable.

TASK. Today is 2026-08-12. A large sweep of the disability landscape in **Halton Region, Ontario** (Oakville, Burlington, Milton, Halton Hills) is nearly complete. Your job is narrow and specific: **open the doors that stayed shut, and settle the questions that stayed open.** Work the list below in order. For each, report either the answer with a source and a verbatim quote, or an honest "still unreachable — here is exactly what I tried."

WHO WE SERVE: a person in Ontario aged 65 or under with a severe lifelong developmental disability, and their family caregiver.

**A. HOSTS THAT DEFEATED EVERY EARLIER ATTEMPT — get inside them**
1. **haltonfasd.ca** — connection refused at 192.250.237.62:443 on every path, 422 through r.jina.ai, and Chrome refused the domain. Try Chrome again, try http, try Google/Bing cache, try the Wayback Machine. What does the Halton FASD Collaborative actually publish — its diagnostic clinic referral route, its 31 partner agencies, its caregiver support group?
2. **oakcl.org (Community Living Oakville)** — 403 to WebFetch and to r.jina.ai; deep paths sometimes work. Get its full service list, addresses and phones. It is one of Halton's three anchor providers and has never been verified on its own site.
3. **ldahalton.ca/information-and-resources/** — 403 three ways. What is on it?
4. **halton.cioc.ca — the keyword search.** Earlier attempts could not find the query parameter (`results.asp` with `SearchType=k`, `Q`, `Ntt=` all failed). Work out how to run a keyword search on this CIOC directory, then search it for: "adult protective", "trusteeship", "guardianship", "Henson", "conductive education", "therapeutic riding", "sexuality", "dual diagnosis", "elopement". Report what the searches return.

**B. QUESTIONS LEFT OPEN**
5. **Hospital and Ontario Health Team boundaries in Halton.** Joseph Brant Hospital (Burlington) vs Halton Healthcare (Oakville Trafalgar, Milton District, Georgetown). Which OHT covers which municipality — Connected Care Halton, Burlington OHT, others? Does this split Burlington off from the rest of Halton the way home care does?
6. **Halton Hills / rural Halton specifically.** Acton, Georgetown, Glen Williams, Norval, Limehouse, Terra Cotta, Ballinafad, plus Milton's rural half (Campbellville, Nassagaweya, Moffat, Brookville). What disability-relevant services actually reach these communities, and which stop at the urban boundary? ActiVan will not cross municipal lines — what does a Glen Williams family do to reach a Milton or Oakville appointment?
7. **French-language services** in Halton for a person with a developmental disability — any designated French-language service provider under the French Language Services Act, any francophone community agency.
8. **The Halton Region "recreation financial assistance" that the Town of Halton Hills points residents to** ("families who have children 0-18 years of age", 1-866-442-5866). Halton Region's own site appears to have no page for it. Does it exist, what is it called, what does it give, and who qualifies?
9. **Milton Transit access+ and Halton Hills ActiVan fares** — the actual dollar amounts, and whether a support person rides free on each.
10. **Special Services at Home (SSAH) in Halton** — one source says the MCCSS Central Region office in Mississauga administers it, another says CWSDS/Halton Support Services does. Which is it, and what does each body actually do?

REPORT, per numbered item: the answer, the source URL, a short verbatim quote, and your confidence. Then:
- **NEW CANDIDATES**: any disability-relevant Halton organisation or program you surfaced along the way that is incidental to the questions above — | name | what it does | catchment | kind | URL | phone | proof |
- **HUNT RECORD**: what you tried per item, including the failures, and exactly which technique got you in when one did.
- **STILL UNREACHABLE**: honestly listed.

No preamble — start with item 1.
```

---

## One caveat for whoever re-runs these

Briefs 8–12 contain **findings from the passes before them** — the r.jina.ai tooling note, named agencies to
snowball from, the two unresolved questions (HARP, APSW), the list of hosts that had defeated earlier
attempts. That is deliberate: they were written *after* pass 1 landed, and a real wave would do the same.

But it means **pass 2 and pass 3 are not independent of pass 1's results.** For E0d that is fine and in fact
required — holding the briefs constant is the whole point. It would NOT be fine to treat briefs 8–12 as
evidence of what a cheaper model can discover unaided, because they hand it several answers.
