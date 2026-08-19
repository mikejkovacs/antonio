# Peel retro sweep — FINDER 04 · PROVINCIAL PROGRAMME → LOCAL DELIVERY AGENT — HUNT RECORD
Written 2026-08-19. SAVE 1 (kept updated as the run proceeds).

## Method
Worked the assigned provincial-programme list and resolved each to its **Peel delivery body**
plus the source that designates it. WebFetch + WebSearch only — no browser (I do not have the
in-app Browser pane; the orchestrator runs browser passes serially). "Ontario" appended to
every web search, without exception.

---

## BROWSER-NEEDED  (exact URL + exact question — for the orchestrator's serial browser pass)

| # | URL | Exact question | Why I could not do it |
|---|-----|----------------|-----------------------|
| B1 | `http://www.officelocator.mcss.gov.on.ca/?q=Mississauga` and `?q=Brampton` | Does the provincial OW/ODSP office locator list any Peel ODSP office **other than** Brampton (370 Main St N) and Mississauga (4 Robert Speck Pkwy)? Is there a Caledon site? | TLS failure ("unable to verify the first certificate") — same block recorded in the Toronto run. Worked around via 211 Central, which is actually richer (it publishes catchment), but the locator is the authoritative enumeration. |
| B2 | `https://oapproviderlist.ca/search/` filtered to Mississauga / Brampton / Caledon | Enumerate the OAP-registered clinicians (OT / SLP / Clinical Supervisor) with a Peel address. How many, and does the UI cap results? | JS-driven search UI; no GET-param query surface found. This is the `fee-for-service / provider layer` explicitly assigned to me and measured at ZERO coverage in Toronto. **Highest-priority browser item.** |
| B3 | `https://www.autismontario.com/find-provider` filtered to Peel | Same question — which providers list a Peel service area. | JS-driven directory. |
| B4 | `https://www.dsocwr.ca/` (contact page) | The published **phone number** for the DSO Central West Dufferin/Peel office at 5975 Whittle Rd, Suite 250, Mississauga. | See below — site returned no phone via fetch; 211 record gave the address but the phone was not surfaced in the search snippet. |

---

## Queries run (all with "Ontario" appended) and what they returned

| # | Query / URL | Result |
|---|---|---|
| Q1 | Peel Preschool Speech and Language lead agency / Infant Hearing / Blind-Low Vision | **ErinoakKids** carries PSL, IHP and BLVEIP for Peel/Halton/Dufferin (+ Waterloo, Guelph-Wellington for IHP). Lead-agency wording not found on ErinoakKids' own pages — see UNSETTLED. |
| Q2 | Peel child & youth mental health lead agency MCCSS designated | **EveryMind = MCCSS CYMH Lead Agency for the Peel Service Area.** Four Core Service Providers named. **Major new layer.** |
| Q3 | SmartStart Hub Peel ErinoakKids | **ErinoakKids hosts the SmartStart Hub for Peel, Halton and Dufferin.** Fills the `smartstart_or_child_access` cell. |
| Q4 | Employment Ontario Service System Manager Peel | **WCG Services = SSM for the Region of Peel** (one of the three 2019 prototype regions). Same SSM as Toronto/York/Ottawa. |
| Q5 | ODSP office Mississauga Brampton address phone | Both offices found on 211 Central **with catchment prose**. Also surfaced `peel.cioc.ca` and `snipeel.ca` as Peel community-index instances. |
| Q6 | Ontario Health atHome Mississauga Halton office address | Mississauga, Etobicoke and Milton offices with addresses; Etobicoke is the head office. |
| Q7 | OAP Peel core clinical services provider list AccessOAP | AccessOAP is province-wide (1-833-425-2445). ErinoakKids delivers OAP Core Clinical Services. `oapproviderlist.ca` is the provincial registry — **JS-only, see B2**. Private ABA clinics surfaced (Peel Autism Services, OBSS, KickStart). |
| Q8 | CWSDS Peel office address phone Passport | **CWSDS Peel office = 75 Watline Avenue, Unit #103, Mississauga L4Z 3E5**; head office 53 Bond St, Oakville. 211 confirms it runs the "Central West Region Passport Initiative" and serves Dufferin/Halton/**Peel**/Wellington. |
| Q9 | Associated Youth Services of Peel address phone programs | AYSP: 160 Traders Blvd E, Suite 100, Mississauga L4Z 3K7 · 905-890-5222 · 1-800-762-8377. |
| Q10 | Healthy Babies Healthy Children Peel Public Health / Infant & Child Development | HBHC delivered by **Peel Public Health** nurses (905-799-7700). Surfaced **Child Development Resource Connection Peel (CDRCP)** — special needs / respite information & referral. |
| Q11 | DSO Central West Region office address | **5975 Whittle Rd, Suite 250, Mississauga L4Z 3N1**; DSOCWR is **administered by Sunbeam Community and Developmental Services** — a host-agency fact we do not currently carry. |

*(Continued in SAVE 2 — see the lower section of this file.)*

## URLs that blocked me, and how I got round them
| URL | Problem | Workaround |
|---|---|---|
| `everymind.ca/.../EveryMind-2024-2027-Lead-Agency-Plan-for-Peel.pdf` | WebFetch reported the PDF as unextractable compressed binary | **SOLVED** — WebFetch still wrote the real file to disk and printed the path; extracted 81 pages / 190,067 chars locally with `pypdf`. This is where the Core Service Provider list, the amalgamation history and the FLS designation came from. |
| `http://www.officelocator.mcss.gov.on.ca/` | TLS: unable to verify the first certificate | NOT SOLVED — **BROWSER-NEEDED B1**. Worked around via 211 Central. |
| `https://www.peelregion.ca/children/inclusion/` | 301 → `http://peelregion.ca/children/inclusion/` (cross-host redirect not followed) | Re-fetched at the redirect target — see SAVE 2. |
| `oapproviderlist.ca/search/`, `autismontario.com/find-provider` | JS-only search UIs | NOT SOLVED — **BROWSER-NEEDED B2/B3**. |

## Traps recorded
- **A 211 Central URL-constructed keyword query returns "No Resources Found" — that is a tooling artefact, not an absence.** The `searchTerm` GET param is not honoured; the JS UI drives it. Use `/record/<id>/agency/` **agency profile** pages instead, which enumerate every site. (Carried forward from the Toronto run and re-confirmed here.)
- Peel has **three** distinct community-index instances that surfaced: `peel.cioc.ca`, `snipeel.ca` (Special Needs Information Peel — disability-specific), and `211central.ca`. Finder 02 owns the 211 axis; I used them only to resolve provincial→local designations.

## Sub-agents
| # | Agent | Brief | Status |
|---|---|---|---|
| A | **opus** — Peel school-board / SEAC axis | PDSB, DPCDSB, CSC MonAvenir, CS Viamonde: special-education plans, **SEAC membership lists** (the measured high-yield artefact — a SEAC seats local disability associations by Reg. 464/97), transition guides. Returns `notes/w0p2_pool/peel/04_sub_schoolboards.md`. Capped at 25 WebSearch calls. | LAUNCHED |
| B | **opus** — ADP authorizers + EarlyON provincial-designation side | Peel ADP authorizers by device category via `data.ontario.ca` CKAN API first; then EarlyON Peel operators + any specialized developmental stream. Returns `notes/w0p2_pool/peel/04_sub_adp_earlyon.md`. Capped at 25 WebSearch calls. | **BLOCKED — "Concurrent subagent limit reached (20)"**, i.e. the other finders' sub-agents saturated the pool. Retried later in the run; I covered its ground myself in the interim. See the ADP and EarlyON sections in SAVE 2. |

## Budget
- **"I ran out of search": NO.** WebSearch calls used by me directly: see the count in SAVE 2. The ~200-call ceiling is per agent-tree and shared with my sub-agents and (empirically) contended by the other finders running in parallel — the sub-agent-B block above is evidence of that contention.
