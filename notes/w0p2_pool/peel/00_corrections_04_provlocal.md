# Peel — corrections proposed by FINDER 04 (provincial → local delivery agent)
2026-08-19. **I did not edit `data/`.** Each item is a proposal for the verifier.

## C1 — `loc_dsocwr` (DSO Central West Region): add the office address and the host agency
- **Current state:** the row carries DSOCWR as Peel's DSO but no office location and no host agency.
- **Proposed addition:** office at **5975 Whittle Rd, Suite 250, Mississauga, ON L4Z 3N1**; catchment as published — "people who live in Dufferin and Wellington Counties, Halton Region, Peel Region and Waterloo Region"; and **DSOCWR is administered by host agency Sunbeam Community and Developmental Services**, one of nine DSOs in Ontario.
- **Evidence:** `https://211central.ca/record/69808261/` · `https://peel.cioc.ca/record/CDR1295` · `https://www.dsontario.ca/agencies/dso-central-west`
- **Blocker:** the **phone number is not recovered** — `dsocwr.ca` was not loaded. See BROWSER-NEEDED B4 in the hunt file. Do not ship an address without the phone if the row's pattern requires both.
- **Confidence:** medium.

## C2 — `loc_cwsds_passport` (CWSDS): add the Peel office and the age-5 respite gate
- **Proposed addition:** **Peel office at 75 Watline Avenue, Unit #103, Mississauga, ON L4Z 3E5** (head office 53 Bond St, Oakville L6K 1L8 · 905-844-7864 · info@cwsds.ca).
- **Proposed addition — a substantive eligibility fact we do not carry:** *"For residential - not applicable; For respite: age five years and up * otherwise services for adults 18 years and older with developmental disabilities"*. **Respite from age five is materially younger than the adult DSO gate**, and a family reading only "adults 18+" would wrongly rule themselves out.
- **Evidence:** `https://peel.cioc.ca/record/CDR0372` — LOADED-OK, record updated 10 Nov 2025.
- **Consistent with the standing fact:** CWSDS serves both Peel and Halton — an extension, not a duplicate. Nothing here hedges the row.
- **Confidence:** high on the address and the quoted eligibility; the quote is directory-sourced, so confirm on cwsds.ca if the row wants a first-party citation.

## C3 — AGE CONFLICT on Peel Inclusion Resource Services: 211 Central is wrong, or stale
- **The conflict:** the 211 Central record (`https://211central.ca/record/69807162/`, **last updated 14 Aug 2026**) states eligibility as *"Children birth-6 years with special needs"*. Three Region-of-Peel-side sources say **12**: the Region's own service page (*"PIRS is available to children 12 years and younger who attend licensed child care in Peel"*), ErinoakKids' PIRS page (*"Children from birth to 12 years who need extra support"*), and the Region's summary prose.
- **Proposed resolution:** use **birth–12**, the Region of Peel's own wording, as the Region is the programme owner. Treat the 211 record as stale despite its recent update date.
- **Why it is recorded here:** the 211 date is *newer* than anything on the Region's side, so a later refresh pass could "correct" the right figure to the wrong one. **This is a trap worth carrying in the row's notes, not just resolving silently.**
- **Confidence:** high.

## C4 — NAMING WRINKLE: "Central Region" vs "Central West Region" for the MCCSS office that runs SSAH/ACSD
- **The conflict:** the cioc/211 records title the office **"Central Region, Special Services at Home (SSAH)"** and **"...Ministry of Children, Community and Social Services, Mississauga - Central Region"**. But the address (6733 Mississauga Road, Suite 200, Mississauga L5N 6J5), the phone (1-877-832-2818) and the catchment (Dufferin, Halton, Peel, Waterloo, Wellington) all correspond to what ontario.ca's regional-office page describes, and Peel's DSO region is **Central West**.
- **Proposed resolution:** do NOT assert either label in user-facing copy. Describe it functionally — *"the ministry regional office in Mississauga that handles SSAH and ACSD for Peel"* — with the address and phone, which are not in dispute. This also avoids colliding with the separate MCCSS **Central West** naming already used for CWSDS and DSOCWR.
- **Evidence:** `https://peel.cioc.ca/record/CDR1678` (updated 27 Mar 2026) · `https://211central.ca/record/71141118/` · `https://www.ontario.ca/page/regional-offices-ministry-children-community-and-social-services`
- **Confidence:** high that the address/phone/catchment are right; unresolved which regional label is current.

## C5 — POSSIBLE DIRECTORY CONFLATION at 75 Watline Avenue, Unit #103, Mississauga
- **The problem:** the Peel cioc/211 index family gives **the same address and unit** — 75 Watline Ave, Unit #103 — for **three different bodies**: CDRCP / InfoPeel (confirmed on cdrcp.com and infopeel.ca), CWSDS's Peel office, and Trillium Health Partners' Child & Adolescent Mental Health Services.
- **Only CDRCP/InfoPeel is first-party confirmed.** 75 Watline is plausibly a multi-tenant building, so this may be genuine co-location rather than an index error — but three agencies at one unit number is a pattern worth checking before any of the three ships an address.
- **Proposed action:** confirm CWSDS's Peel address on cwsds.ca and THP's clinic address on trilliumhealthpartners.ca before shipping either.
- **Confidence:** high that the conflation risk is real; unresolved which (if any) entry is wrong.

## C6 — POSITIVE VERIFICATION, no change needed: the Peel `community_legal_clinic` cell is complete
- **North Peel & Dufferin Community Legal Services** "assists people who live in **Brampton, Caledon, and Dufferin County**"; Mississauga residents go to **Mississauga Community Legal Services**. Both are already carried. **Caledon IS covered** — the open question in the brief resolves cleanly, with no gap and no third clinic needed.
- Both clinics share `http://www.legalclinicsinpeel.ca/`. North Peel & Dufferin: 24 Queen Street East, Suite 700, Brampton · 905-455-0160 · 1-866-455-0160. Its named core work includes "Ontario Works, Ontario Disability Support Program (ODSP), Canada Pension Plan (CPP)".
- **Evidence:** `https://www.legalaid.on.ca/legal-clinics/north-peel-dufferin-community-legal-services/`
- **Confidence:** high. **Recorded as a verification, not a correction** — but worth logging so a later sweep does not re-open it.

## C7 — Peel's `oh_athome_branch` inventory entry is incomplete as written
- **Current state:** the inventory records Peel's Ontario Health atHome as "Mississauga Halton", flat.
- **The problem:** that is right for **Mississauga** and **not established for Brampton or Caledon**, which are not in the Mississauga Halton area. No source I loaded publishes a municipality-level boundary for the branch.
- **Proposed action:** do not ship "Peel = Mississauga Halton" as a bare fact. Either qualify it to Mississauga, or resolve the Brampton/Caledon branch first — logged as **phone-ledger P04-2**, and the highest-consequence unknown in this finder's output.
- **Confidence:** high that the current framing is incomplete; the replacement fact is unresolved.
