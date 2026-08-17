# Phone ledger — facts that are published nowhere

**Six-test #5 is *verifiable contact*, and some facts simply are not on the web.** The locked
decision (owner, 2026-08-11) is **thin-where-real**: a row whose operational tail can only be
confirmed by phone ships thin, with the gap tracked here, rather than being held back or guessed at.
`low` confidence still does not ship — a thin row is one whose *known* facts are verified, not one
whose facts are uncertain.

Calls go out in **consolidated batches on the owner's cadence**, not one at a time. Agents cannot
make them; that is the point of the ledger.

## How to use it

- **Adding a line** (any wave, any session): one line per missing fact, not per row. Give the exact
  question to ask — the person making the call should not have to reconstruct why.
- **`status`:** `open` → `queued` (in the next batch) → `answered` (with the date) → `closed`
  (the row was updated and regenerated) or `unreachable` (record how many attempts, and what the row
  says instead).
- **Closing a line:** update the row in `data/`, bump its `last_verified_date`, run
  `sh scripts/regenerate_artifacts.sh`, then mark the line closed **with the commit**. An answered
  fact that never reached the data is worse than an open line, because the ledger now lies.
- A field-level correction to an already-covered area is **slice-only** post-E0 — narrow gate
  (`landscape_onboarding_runbook.md` §4A). Batch the closures, then gate once.

## Open

| Area | Row | Missing fact | Question to ask | Number | Added | Status |
|---|---|---|---|---|---|---|
| halton | prog_burlington_specialized_transit | support-person card issuance: who signs off, what proof | "Does the Handi-Van support-person card need a physician signature, and is there a form?" | *to fill* | 2026-08-12 | open |
| halton | prog_milton_access_plus | same, for Milton access+ | as above | *to fill* | 2026-08-12 | open |

| halton | prog_halton_harp *(not yet a row)* | Is the Halton Accessibility Repair Program accepting applications in 2026-27, and on what terms? | "Is HARP still open? Grant $5,000 + forgivable loan $10,000 — are those still the amounts, and what are the current income and property-value caps?" | 311 / 905-825-6000, ask Housing Services | 2026-08-12 | open |
| halton | *(geography — no row yet)* | Which agency delivers the Adult Protective Service Worker program in Halton? | "Do you have an APSW for Halton, or is it delivered under another title such as service coordinator?" | DSO Central West 1-888-941-1121 | 2026-08-12 | open |
| halton | prog_halton_hills_activan | The ActiVan cash fare | "What does a one-way ActiVan trip cost?" — $4.00 appears in a search snippet; no live Town page states it and the CIOC record deliberately declines to | 905-702-6435 | 2026-08-12 | open |

*(E0c added the three lines above. HARP and APSW are the two questions the blind Halton validation could
not settle from the web at all: HARP's public page 404s while the Region's own 2026 council report records
it delivering, and no Ontario source anywhere lists APSW agencies — 211 returns APSW records for five other
regions and none for Halton.)*

*(The two Halton lines are carried forward from the roadmap's standing "Burlington/Milton
support-person cards — verify by phone" item, which is the ledger's founding entry. Every wave
appends its own.)*


### Added by W0 (2026-08-17) — the Halton batch's verification tail

These are the questions W0's verification could NOT settle from the web, listed with the exact
wording to use. Several are more valuable than a missing row: the Safe Beds one is a fact a
family could be hurt by us guessing at, and it is deliberately unpublished in either direction.

| Area | Row | Missing fact | Question to ask | Number | Added | Status |
|---|---|---|---|---|---|---|
| halton | loc_cmha_halton / Halton Safe Beds | **Whether Joseph Brant PES can place someone into a Safe Bed directly, or only via police.** Two ORG-OWNED sources contradict each other: CMHA Halton says "sole referral source: Halton Regional Police Services only"; Joseph Brant's own page says PES works with COAST "including accessing their Safe Beds". Unpublishable either way. | "If a family brings someone to Joseph Brant's ED tonight in a mental health crisis, can PES place them directly into a Halton Safe Bed, or does PES have to call police to make that happen?" | COAST 1-877-825-9011 or JBH PES 905-632-3737 ext. 2023 | 2026-08-17 | open |
| halton | prog_milton_access_plus | The access+ fare. Milton's conventional cash fare is $4.25 from 2026-01-02, but the access+ page never restates a fare and one unofficial source calls it free. The E0c backlog's "resolved: $4.25, SPLIT covers 100%" is NOT confirmed for access+ specifically. | "Does Milton access+ charge the same $4.25 cash fare as conventional Milton Transit, or a different amount — and does SPLIT cover it in full?" | 905-864-4141 / transit@milton.ca | 2026-08-17 | open |
| halton | loc_camelot_centre, loc_jigsaw_centre | Day-programme fees — neither publishes a rate, and the fee decides whether Passport can cover a useful number of days. | "What does a day cost, and can Passport funding be billed directly?" | Camelot 905-633-7700 · Jigsaw 289-981-9048 | 2026-08-17 | open |
| halton | *(no row — candidate only)* | Whether Community Living Oakville runs an adapted/accessible yoga programme at all. An exhaustive W0 search found ZERO mention across oakcl.org, its sitemap, three annual reports, the community index and hipinfo — only an unreadable Facebook caption thanking a local yoga studio for supporting an event. The candidate may have come from a source no tool can reach. | "Do you currently run or host an adapted or accessible yoga programme? Who is eligible, is it free, and how does someone join?" | 905-844-0146 | 2026-08-17 | open |
| halton | loc_links2care / prog snow | Whether the Town of Halton Hills FORMALLY routes windrow/snow requests to Links2Care, or whether Links2Care simply happens to run a qualifying service. W0 confirmed the second, not the first. | "When a resident with a disability asks the Town about driveway windrow clearing, do you refer them to Links2Care by name?" | Halton Hills 905-873-2600 | 2026-08-17 | open |
| halton | prog_clnh_safebed_respite | The programme's funding/capacity figure. The backlog's "HRCIF-funded $264,117 in 2025" could not be confirmed anywhere; a different $212,400-over-three-years HRCIF respite figure surfaced with no confirmed attribution. Deliberately NOT carried into the row. | "How many emergency safe beds does the Developmental Emergency Safe Bed Respite programme run, and what is the referral route besides DSO?" | CLNH 905-878-2337 | 2026-08-17 | open |
| halton | loc_bob_rumball_milton | The Milton site's adult age band and its ODSP/DSO registration wording — the org site names the address but not the programme detail. | "For the Milton site: what ages do you serve, and do you require DSO registration?" | 416-993-7008 (TTY 416-449-2728) | 2026-08-17 | open |
| halton | loc_cwsds_passport | CWSDS's CURRENT supportive-living home count. The backlog says 11; the only reachable source (a 2021-22 annual report PDF) says 13, and the /our-services/ pages 404 while still indexed. Neither number is safe to publish. | "How many supportive-living homes do you operate today, and is the STATE dual-diagnosis unit still four beds?" | CWSDS via DSO Central West 1-888-941-1121 | 2026-08-17 | open |
| halton | prog_burlington_embracing_ability, prog_halton_camp_unity | Adult-stream pricing for Embracing Ability; current-year fee and dates for Camp Unity. Both ship thin. | "What does the adult stream cost?" / "What are this year's Camp Unity dates and fee?" | Burlington Soccer Club · ROCK 905-878-9785 | 2026-08-17 | open |
| halton | *(candidate — SMILE Canada Accessibility Fund)* | Whether the fund's catchment actually includes Halton. The backlog recorded "Halton catchment confirmed"; W0 could not confirm it anywhere. Not shipped as a row. | "Does the Accessibility Fund serve families in Halton Region?" | SMILE Canada | 2026-08-17 | open |
| halton | prog_hrps_vulnerable_person_registry | Low priority: whether Project Lifesaver was folded into the registry or simply ended. W0 established its ABSENCE across four independent checks but found no "programme ended" announcement. | "Is Project Lifesaver still offered in Halton, or has it been folded into the Vulnerable Person Registry?" | 905-825-4777 ext. 5239 | 2026-08-17 | low |

## Closed

| Area | Row | Missing fact | Answer | Answered | Commit |
|---|---|---|---|---|---|
