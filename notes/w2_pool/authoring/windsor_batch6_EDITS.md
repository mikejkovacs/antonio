# Windsor batch 6 — EDITS and notes for carried rows / area routing prose

Batch 6 = the language axis (W232–W236). Author: claude-opus-5, 2026-09-14.
**No EDIT verdicts in this batch** — no carried row in `data/` is touched by any of the five
candidates (the verifier's `already_carried` check returned no hit on "CMHA Windsor", "mwcp",
"themcc", "multicultural council", "wwwwiw", or "ncce" against `data/` or the pool register).

## Not a row — routing sentence for the area's routing prose (W235, REJECT-AS-ROUTING)

**Target:** the Windsor-Essex area routing prose (the coverage/routing text that ships with the area,
not a `data/` row). Source: `notes/w2_pool/windsor/verify_batches/batch_6_verdicts.md` § W235;
finder `notes/w2_pool/windsor/findings/17_axis_language.md` :: NCCE.

**Why it is not a row:** New Canadians' Centre of Excellence Inc. (NCCE) is real, current
(eriestclairhealthline.ca record id=40893, "last completely updated August 11, 2025"), and its
Translation & Interpretation service reaches all eight non-Pelee municipalities (healthline Area
Served: "Windsor and Essex County"). But its eligibility is IRCC-status-coded — healthline
Eligibility / Target Population: "Permanent Residents and Convention Refugees" — with no
disability-specific programme anywhere in its own description or the independent record. Under the
axis inclusion rule (a language service ships only where it has a disability hook or is the door a
disabled person's family in that language actually uses) that is routing knowledge, not a row. It
structurally excludes both populations the axis exists for: long-settled / Canadian-citizen Low
German Mennonite families (not IRCC-tracked) and migrant agricultural workers on temporary
SAWP/TFWP permits.

**Routing sentence to place in the area prose (verifier's wording, lightly plain-languaged):**

> NCCE (519-258-4076, 660 Ouellette Ave, Windsor) offers free interpretation and appointment
> accompaniment — including to doctors' offices and Children's Aid — but only if you hold
> Permanent Resident or Convention Refugee status; it has no disability-specific program. A
> migrant worker on a temporary permit or without status isn't eligible there, and neither is a
> long-settled family who isn't IRCC-tracked. For a disability-relevant language door that isn't
> status-gated, use MCC's Language Services (519-255-1127; `loc_mcc_windsor_essex_language_services`)
> instead — and for a migrant worker in Leamington/Kingsville, MWCP (519-992-1677; `loc_mwcp`).

URL the verifier loaded, if the prose wants one: `https://www.ncceinc.org/translation-interpretation/`
(200; the page's own WP `modified` is 2019-09-03 — stale at the page grain, current at the org grain).

## Notes for the orchestrator (not edits)

- **W234 freshness flag:** `themcc.com`'s WP REST exposes an unpublished draft
  `/translation-interpretation-draft/` modified 2026-07-08, a year newer than the live page
  (2025-07-28). Not shipped. Re-check `loc_mcc_windsor_essex_language_services` early in the next
  refresh pass — MCC may replace the live page.
- **W236 tel-href trap:** `wwwwiw.org/mental-wellness/` prints 519-915-5588 ext. 701 but the
  `tel:` link behind it dials 519-973-5588 (the switchboard). The row ships the printed number and
  opens its summary on the trap. Invisible to URL/status checks — a human re-reads label + href at
  each refresh.
- **W232 linkage:** if W141 (CMHA-WECB Justice Support Services) ships as a branch-level row,
  set `parent_org` / cross-link with `loc_cmha_windsor_essex_focused_recovery` at merge; this
  batch carries the branch name in `parent_org` as prose only.
- **W233 corroboration gap** is named in the row's summary and notes (single-witness on
  existence; clinical substance of "mental health support" unconfirmed). One phone call or a CRA
  charities search closes it.
