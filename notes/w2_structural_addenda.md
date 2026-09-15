# W2 — Windsor: structural addenda (rules that decide verdicts and rows)

Read by every verifier and author AFTER `notes/w1_pool/00_verifier_brief.md` and the W2 addendum.
Sources: Phase A (`notes/w2_pool/windsor/00_phase_a.md`), the finder passes, and the Fable critic
(`findings/16_critic.md` §S1–S6). Where a row and this file disagree, this file wins until a
first-party source says otherwise — and then quote both sides.

## The shape of the area

1. **The City of Windsor holds the CMSM designation AND runs the counter for all nine.** Ontario
   Works from two City offices — 400 City Hall Square East, Windsor, and **33 Princess Street
   Unit 130, Leamington** (519-255-5200 / 1-866-925-2022); the child-care fee subsidy county-wide
   via the City's Children's Services (OneHSN, 519-255-5312); social housing as service manager,
   the waitlist delegated to the Central Housing Registry – Windsor Essex County (Windsor and Town
   of Essex offices). The County of Essex has no human-services department and says so. New OW
   applications start with the province (Ontario.ca/SocialAssistance, 1-888-999-1142).
2. **Pelee is a single-tier township and is NOT in the County of Essex.** "Windsor and Essex
   County" / "Windsor-Essex" is, read literally, silent on the island. `serves_municipalities`
   includes Pelee ONLY where the body names it or is a designated/provincial system (OW,
   child-care subsidy, CHR-WEC, DSO, Ontario Health atHome, WECHU, Essex-Windsor EMS, GECDSB —
   the one body that enumerates "Pelee Island"). Otherwise write the row without Pelee and say
   why. A plausible "all nine" is wrong for the ferry-bound town on most rows. (Critic S2.)
3. **The county community-support tier is FOUR operators with four catchments, never one
   "CareLink" row** (Critic S1): VON (Windsor) · Community Support Centre of Essex County (CSC —
   Lakeshore, Tecumseh, Essex) · Amherstburg Community Services (ACS — Amherstburg, LaSalle,
   Harrow, McGregor) · South Essex Community Council (SECC — Leamington, Kingsville, Wheatley).
   Meals, medical rides, friendly visiting, day programmes, energy-bill help: PER OPERATOR with
   that operator's catchment. "No transit since 2026-04-30" answers for Essex route to CSC and
   for Kingsville to SECC.
4. **The service list is PER SITE, and the south county has counters** (Critic S3): Erie Shores
   HealthCare's resource list shows Leamington sites for CMHA (215 Talbot St E), weCHC (33
   Princess St Ste 450), Maryvale (249 Sherk), Windsor-Essex Housing Connections (215 Talbot E),
   SACC (215 Talbot E), Teen Health (33 Princess Ave). Before a Leamington or Kingsville family
   is sent 50 km to Windsor, the row states whether a Leamington counter exists.
5. **French-language rights are six of nine** (Critic S4): Windsor, Amherstburg, Essex, LaSalle,
   Lakeshore, Tecumseh are FLSA-designated (O. Reg. 272/25); **Kingsville, Leamington and Pelee
   are NOT.** Designation under O. Reg. 398/93 is per PROGRAMME, not per body (Community Support
   Centre of Essex County: specific programmes only). "Essex" in a source means the Town, the
   County, or the whole area — four geographies under one word (Special Olympics
   Leamington-Essex, Community Living Essex County, Essex County Warriors, the Town of Essex's
   C.A.R.E.); never infer the spine's `Essex` from the word.
6. **Emergency communication is a three-way split** (Critic S5): Windsor Police is the PSAP for
   Windsor AND Amherstburg (its Vulnerable Persons and Autism registries cover both — an
   Amherstburg family uses them, not Project Lifesaver alone); the OPP Provincial Communications
   Centre answers for Essex, Kingsville, Leamington, Lakeshore, Tecumseh (Text-with-9-1-1 live
   there since 2015 per the County's own post; the OPP detachment's Action Plan never names
   Project Lifesaver); LaSalle Police is a third body whose PSAP arrangement no source states.
   Rows touching 9-1-1 carry three answers. Windsor-Essex Project Lifesaver is region-wide and
   was waitlisting new bracelet clients at the sweep date.
7. **Home care is Erie St. Clair for all nine** (41 sourced full codes); the N8L FSA (Belle River
   urban) is absent from the atHome router — a gap, not a boundary. DSO is South West (CSCN)
   **with a real Windsor office — Unit 309, 3200 Deziel Drive, 519-945-3797** (W039; Phase A's
   "no DSO office" line is superseded). Passport is CSCN; Direct Funding (attendant services)
   routes through London's ILCLA — there is no local independent-living centre.
8. **Transit** (Phase A + 05/11): the Leamington–Windsor line ENDED 2026-04-30 (County Decision
   285-2025, lost 6–7); Essex and Kingsville have no conventional transit; LT-Go (Leamington
   on-demand) does NOT cover the Windsor trip; Lakeshore has none; Pelee is the OSTC ferry.
   Handi-Transit is a City-contracted non-profit with no website; its LaSalle eligibility is
   contradictory and unresolved after 201 council PDFs — say so. The APP fare subsidy's income
   test differs by municipality (Windsor MBM; LaSalle/Leamington LICO) — ship the phone lines.
9. **Property-tax relief**: the seven county towns are bound by County By-law 04-2004 as amended
   by 2021-05 (ODSP qualifies on receipt; **2021-05 repealed the requirement that arrears be paid
   in full first**); Amherstburg and Tecumseh do not publish it — "apply to your Treasurer by
   September 1", not "not available". Windsor's is a DEFERRAL plus s.357(1)(d.1) relief. **Pelee
   has no instrument** (single-tier, outside the County by-law; 1997–2026 register swept).
10. **Caldwell First Nation (Leamington) does NOT administer Ontario Works** — no spine
    exemption; it runs its own health (NIHB navigation, medical transportation, Jordan's
    Principle), housing and employment services. Walpole Island runs its own OW but is outside
    this area.
11. **Service dogs**: Lions Foundation Dog Guides has six of seven client streams CLOSED; Autism
    Dog Services, National Service Dogs and COPE exclude Windsor-Essex by catchment — the third
    area in a row where the honest answer is "closed or not here", dated.
12. **A proposed new axis, unswept** (Critic S6): non-official-language communities — Low
    German-speaking Mennonites and Spanish-speaking migrant workers in Leamington/Kingsville
    (CMHA's Low German programme; the Migrant Worker Community Program; SECC's Arabic/German/
    Portuguese/Spanish service). Being swept as `17_axis_language`; its finds verify after.

## For verifiers specifically

- The batch CSV carries PASS-1 values. **`batch_N_amendments.md` carries every later block that
  amends a row** — read it first; where they disagree, the later block is the claim to test.
- `already_carried` is answered from `data/` AND the register. Carried rows this wave has
  already found short of Windsor-Essex: `loc_cscn` (Windsor office), `prog_soahac_jordans_principle`
  (Windsor site), `loc_epilepsy_swo` (covers Windsor-Essex since 2011), `loc_karis`, `loc_regional_support_associates`.
- `autismservicesinc.com` is a real charity serving SEO-spam-injected content — do not ship a URL
  from it without the warning; `wetra.org` is parked (real site `wetra.ca`); Windsor Essex
  Brokerage's `.com` is squatted (successor `webps.ca`); `carelink.ca` is a parked domain, not
  the network; `communitysupportcentre.ca` shows a maintenance splash but its `wp-json` is live.
