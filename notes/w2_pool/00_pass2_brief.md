# W2 — pass 2 brief (Windsor), read AFTER the finder wrapper and the addendum

Pass 1 landed nine modalities and a 145-row register (`notes/w2_pool/windsor/windsor_pool_v2.csv`
— READ IT FIRST: every name in it is already found; your job is what it does NOT hold). The
stopping rule is two consecutive passes across the full table surfacing zero new candidates,
and a pass that only repeats earlier angles cannot count as dry. Pass 2 is therefore three
agents with genuinely different ways IN.

**⛔ THERE IS NO WEBSEARCH BUDGET.** The 200-call ceiling is shared across this whole session's
agent tree and pass 1 exhausted it in fifteen minutes. Do not call WebSearch — it will be
refused and the refusal is not a finding. Everything pass 1 found came from direct URLs, sitemaps,
`wp-json`, eSCRIBE enumeration, the healthline and registers. That is the whole toolkit now.

Common rules (from the wrapper and addendum, restated because they bind harder without search):
follow redirects; verify by the content you came for; rotate clients (plain curl → browser
headers → `--http1.1` → `r.jina.ai` → real browser) before recording any host blocked; never set
`Accept-Encoding` by hand; strip HTML comments before believing a banner; read the `tel:` href;
read the policy and the form, not only the page; enumerate registers, never grep them for the
area name; an absence carries its grain; "we carry this body" ≠ "we carry what it does"; grep
`data/` AND the register before calling anything new; run the extractor on your own output
(`python3 scripts/w1_extract_pool_candidates.py --area windsor --pool-dir notes/w2_pool --dry-run`)
and fix any heading it cannot read; write early, re-save often; sub-agents ≤2, one level deep,
claude-sonnet-5 named and declared — and the concurrency cap is 20 across the tree, so a
refused spawn is normal: do the work yourself.

Output: `notes/w2_pool/windsor/findings/<nn>_<name>.md` + `<nn>_<name>_hunt.md`; scratch at
`…/scratchpad/w2_<nn>_<name>/`. Candidates at `### <Name>` with the fixed labels. Do not commit.

## 11_pass2_gapfill — close the named gaps, every one with a URL or a stated reason

From the nine hunt records (`notes/w2_pool/windsor/findings/*_hunt.md` — read their "caps /
truncations / could not settle / leads not yet pursued" sections yourself):
- **Windsor's own council business** was never opened: `opendata.citywindsor.ca/Tools/CouncilAgendas`
  enumerates every meeting since 2022 with Agenda/Minutes links. Open the 2025-03 → 2026-09
  agendas and minutes (PDFs), grep locally for Handi-Transit, accessible, disability, ODSP,
  respite, housing benefit, fee assistance, Children First, Community Living, Project Lifesaver,
  snow, tax relief, Residential Services Homes. This is the largest municipality's council layer
  and neither pass-1 agent had budget for it.
- **The County's RSH per-diem PDF** (`coe-pub` `FileStream.ashx?DocumentId=28388`, 2026-03-04):
  read it; what is the rate, who sets it, which homes — the board-and-lodging subsidy class
  Ottawa carries (`prog_ottawa_residential_services_homes`) and Windsor-Essex does not.
- **Forms never opened:** Windsor's s.357(1)(d.1) Extreme Poverty/Sickness tax-relief forms (Tax
  Relief Application, Financial Disclosure, Attending Physician's Form); Windsor's Tax Deferral
  application PDF; Kingsville's Rec-for-All application PDF (byte-verify); ALSO's Client Handbook.
- **Two 404s that read live in snippets:** `fswe.ca/programs/support-services/avenues-support-services/`
  and `clwindsor.org/administration-of-passport-funds/` — real browser, or the sites' sitemaps
  / `wp-json` for the moved path. `jmccentre.ca` `wp-json` behind Cloudflare — browser.
- **JS-rendered pages named as leads:** Community Living Essex County's partner pages (APEX,
  Essex County Heroes Athletic Club, New Day); Miracle League of Riverside; HDGH's Dual Diagnosis
  Outreach Service page; `lwspecialolympics.com`; TVCC's service-area page (does TVCC reach
  Windsor-Essex at all? — a correction candidate either way).
- **Rosters:** GECDSB's SEAC member-association roster (WECDSB's was extracted; GECDSB's was not);
  CSC Providence's CCED roster; a full-year Viamonde CCED read.
- **Registries the five OPP-policed municipalities may run** (Essex, Kingsville, Leamington,
  Lakeshore, Tecumseh) distinct from Project Lifesaver — per-detachment pages on `opp.ca`, each
  town's site, and the Town of Essex's 2024 vulnerable-persons-registry story (stalled?).
- **Contacts never captured:** Windsor-Essex Down Syndrome Association, Brain Injury Association
  of Windsor Essex County, Rose City Riot, Lola's Round Table; CNIB Windsor's suite/phone;
  Children First's claimed Kingsville office; the Windsor After Stroke weekday.
- **Handi-Transit's LaSalle eligibility contradiction** — the Transit Windsor Accessibility Plan
  (PDF) and any LaSalle-side agreement; state what each says.
- **Records:** the County decision that actually ended LTW funding (not the Oct-2025 bridge);
  any 2025–26 council record on Amherstburg's/Tecumseh's non-publication of the s.319 relief.
- Kingsville "Union" (a first-party source or drop); the N8L router gap (report only).

## 12_pass2_angles — six structurally new ways in

1. **The by-law registers of all nine municipalities, enumerated** — fees-and-charges schedules
   (a disability or income clause is often a line, not a page), accessible-parking and
   accessibility by-laws, snow by-laws, s.319/s.357 instruments, the County's 04-2004/2021-05,
   and Pelee's full register (no s.319 instrument? confirm from the register, not a page).
2. **Procurement and contract awards as a provider index** — the Handi-Transit contract, Transit
   Windsor's specialized-transit and Route 25 agreements, the P2P service agreement, the City's
   Community Development grants, any CHPI/HPP transfer agreements: council reports name the
   bodies that actually deliver.
3. **The City of Windsor's service catalogue / A–Z, enumerated, reading eligibility per entry**
   (pass 1 left the A–Z undone) — and the same for the County's site.
4. **The MCCSS/MOH transfer-payment recipient lists, ENUMERATED under their real names:** the
   Public Accounts "Detailed Schedule of Payments" on data.ontario.ca (recipients with a
   Windsor/Essex address or a Windsor-Essex programme line; existence at a past date, never
   currency) and `dsontario.ca/funded-services` (the six Windsor-Essex names pass 1 did not
   deep-dive: read each body's own site and programme list).
5. **Hospital and post-secondary surfaces as provider pages** — Windsor Regional Hospital's full
   A–Z service list, Hôtel-Dieu Grace Healthcare's community programmes (Regional Children's
   Centre, ABI, Dual Diagnosis), St. Clair College and the University of Windsor (community
   clinics, psychology/speech/hearing services families can access, disability-services
   partnerships) — the test is whether a family in the community can use it.
6. **French as a PRIMARY route, not a check** — the Centre communautaire francophone
   Windsor-Essex-Kent, ACFO Windsor-Essex-Chatham-Kent, Csc Providence's and Viamonde's family
   and special-education services in French, the French pages of each O. Reg. 398/93-designated
   body (designation is per programme — say which), and the healthline's language filter.

## 13_pass2_index_snowball — the indexes and the leads, exhausted

1. **`eriestclairhealthline.ca` `alphaListing.aspx` for ALL 26 letters, region `WindsorEssex`**
   (pass 1 covered 12 letters in the lead and a keyword subset in a sub-agent) — read the
   eligibility prose of every record, not the name; the "People with Disabilities" node is empty
   platform-wide, so the alpha listing is the enumeration. Check whether a second region value
   exists (the healthline splits regions elsewhere).
2. **The Windsor-Essex OHT partner list (~40) read as programme HOLDERS**, not referral points —
   each partner's own programme list.
3. **Funder grantee lists as programme indexes:** United Way Windsor-Essex's funded agencies (the
   annual report PDF — no page-level roster exists), the Windsor-Essex Community Foundation's
   funds and grant recipients, and **the Ontario Trillium Foundation's open grant data**
   (`otf.ca` / data.ontario.ca — enumerate grants to Windsor-Essex organisations with a
   disability keyword in the project description; it is a provincial register nobody in W1
   used).
4. **One more snowball level on every LEAD the register and hunt files name:** Up About Down's
   ~10 unexplored partners (All Level CrossFit, I Can Shine, In Honour of the Ones We Love,
   Industry Dance, Kind Minds, Sunshine Dance, Chasing Hazel Foundation, Lola's Roundtable,
   Sharing A Purpose, Ensemble), Sandwich Teen Action Group, Rose City Riot, the Essex County
   Warriors, the Windsor-Essex FASD Support Group, Harmony in Action, St. Francis Advocates,
   WEEG — each to the six-test bar or an explicit lead/exclusion with the reason.
5. **Community Living Windsor's and Community Living Essex County's child pages, per programme**
   — eligibility, fees, catchment per service line (pass 1 enumerated the lists, not the pages).
