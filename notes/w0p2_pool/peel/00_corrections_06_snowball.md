# Peel — Modality 06 AGENCY SNOWBALL — CORRECTIONS to what we already carry

Corrections only. I did NOT edit `data/`.

---

## C1. Mississauga Community Legal Services — WRONG ADDRESS in the wider record, and our likely domain does not resolve
- **Carried as:** an organisation (Mississauga Community Legal Services).
- **What is wrong:** two conflicting addresses are in circulation.
  - Legal Aid Ontario and settlement.org publish **"130 Dundas St E, Suite 504, Mississauga ON L5A 3V8"**.
  - The clinic's **own website** publishes **"Unit 104 – 1270 Central Parkway W, Mississauga, Ontario L5C 4P4"**, phone **905-896-2050**, fax 905-273-4255.
- **Correct value:** the clinic's own site is authoritative — **Unit 104 – 1270 Central Parkway W, Mississauga ON L5C 4P4**. The clinic has moved; the funder's own directory is stale.
- **Also:** the domain `www.mississaugalegal.ca` **does not resolve (DNS ENOTFOUND)**. The live domain is **`mississaugalegalclinic.ca`**. If we carry the former, it is dead.
- **Hours (new depth):** Mon–Wed 9:30am–5pm · Thu **1pm–5pm** (late open) · Fri 9:30am–5pm · closed for lunch 12:30–1pm.
- **Disability relevance:** the clinic itself states it assists with "Ontario Works (OW), Ontario Disability Support Program (ODSP), and Canada Pension Plan – Disability (CPP-D)", including ODSP application denials and the **Disability Adjudication Unit (DAU)** appeal process.
- **Source:** https://www.mississaugalegalclinic.ca/legal-topic/income-assistance/ — LOADED-OK. Conflicting source: https://www.legalaid.on.ca/legal-clinics/mississauga-community-legal-services/ (via search result).
- **Confidence:** high on the domain (DNS is dispositive); high on the address being the one the clinic itself publishes.
- **UNSETTLED:** a **satellite clinic at Malton Neighbourhood Services, 3540 Morning Star Dr, Thursdays 3pm–6pm** appears in the search record but was NOT on the clinic page I loaded, and `maltonneighbourhoodservices.com` **does not resolve**. Do not ship the satellite without a browser check — see BROWSER-NEEDED.

---

## C2. North Peel & Dufferin Community Legal Services — full contact block and catchment confirmed, plus a domain we may not have
- **Carried as:** an organisation; another modality already confirmed the catchment includes Caledon.
- **Adds / confirms:** website **https://www.northpeeldufferinjustice.ca** (note: the domain is nothing like the org name — easy to have wrong). Address **24 Queen St E, Suite 700, Brampton ON L6V 1A3**. Office **905-455-0160**, toll free **1-866-455-0160**, **info@npdcls.clcj.ca**. Hours Mon–Fri 9am–5pm.
- **Eligibility as published:** "**Low income individuals residing in Brampton, Caledon and Dufferin County**" — this independently re-confirms Caledon.
- **Accessibility depth worth carrying:** "Interpretation available in over 200 languages; services offered remotely and in-person."
- **Source:** search record consolidating legalaid.on.ca, settlement.org and 211; the org's own domain identified but not itself loaded.
- **Confidence:** medium-high (multi-source agreement; org site not directly loaded).

---

## C3. CWSDS — our row understates it. It is not only the Passport agency, and it has a MISSISSAUGA footprint
- **Carried as:** "Central West Specialized Developmental Services (CWSDS, Passport agency)" — Passport agency for both Peel and Halton.
- **What is incomplete:** CWSDS publishes **seven** service lines, of which Passport is one:
  1. **STATE — Short-Term Assessment and Treatment Environment**: "Specialized short-term assessment and treatment to persons living with **dual diagnosis**".
  2. **Community Networks of Specialized Care** — regional coordination across "healthcare, social services, and community partners".
  3. **Community Participation Supports** — "Person-directed plans that focus on each person's interests, strengths, and aspirations".
  4. **Passport Program** — contact **905-844-8888 Ext. 422 / passport@cwsds.ca**.
  5. **Supportive Living Services** — catchment named as "**Oakville, Burlington, Mississauga, Halton Hills, and Georgetown**" ⇐ **a Mississauga (Peel) footprint we do not carry**.
  6. **Dual Diagnosis Services** — "people with **co-occurring intellectual and mental health challenges**", catchment "Central West Region".
  7. **Respite Services** — Central West Region; children/youth (adults via Halton Support Services); referral "call **905-844-7864** or contact **intake@cwsds.ca**".
- **Also:** for adults 18+, CWSDS itself says the initial access route is **Developmental Services Ontario (1-888-941-1121)** before a CWSDS referral.
- **Head office:** 53 Bond St, Oakville ON L6K 1L8 · (905) 844-7864 · Charitable Reg. 107790263 RR0001.
- **Source:** https://cwsds.ca/ , https://cwsds.ca/program-and-services/ , https://cwsds.ca/how-to-access-services/ — all 403 direct, all LOADED-OK via r.jina.ai.
- **Confidence:** high on the service list and the two named contacts; medium on per-service eligibility (the site does not publish it).
- **NOTE — the standing "CWSDS serves both Peel and Halton" fact needs a qualifier:** it holds for **Passport**, but the respiteservices.com wind-down notice names **Halton's** respite-registry host as CWSDS and **Peel's** as **CDRCP**. So CWSDS is NOT the Peel respite registry host. See §C4.

---

## C4. respiteservices.com is DEAD as a front door — dated, with a named successor for Peel
- **Correction:** the province-wide `respiteservices.com` front door carries the notice "**effective April 1, 2025, this site no longer operational**", because "The Geneva Centre in Toronto end[ed] its role as owner and host."
- **Peel is NOT orphaned:** the same notice names **"Peel – Child Development Resource Connection Peel"** among 16 surviving regional host arrangements, and Peel's instance is live at **https://infopeel.ca/respite** (free; family registration https://infopeel.ca/caregivereg, provider registration https://infopeel.ca/providers; **905-890-9432 · peelrespiteservices@cdrcp.com**).
- **Why this is a correction and not just a find:** **DSO Central West's own /community-resources/ page still links respiteservices.com as a live resource.** If we mirror that link we send Peel families to a dead site. Point at infopeel.ca/respite.
- **Source:** https://respiteservices.com/about-us/ — LOADED-OK · https://infopeel.ca/respite — LOADED-OK · https://www.dsocwr.ca/community-resources/ — LOADED-OK.
- **Confidence:** high — dated closure notice plus a live named successor.

---

## C5. Community Living Mississauga publishes a STALE link for Options Mississauga
- **Correction:** CLM's /links-resources/ page publishes `http://www.optionsmississauga.com/`, which **302-redirects to `http://www.optionsmississauga.org/`**. The `.org` is the live site. Minor, but it is the link a Peel family following a carried org's resources page would hit.
- **Same page, second stale link:** it publishes `https://www.kidspathwayspeel.com/`, which **301-redirects to `https://infopeel.ca/kpp`**.
- **Source:** https://www.clmiss.ca/links-resources/ — LOADED-OK; both redirects observed directly.
- **Confidence:** high.

---

## C6. `www.bccl.ca` is a PARKED DOMAIN — Brampton Caledon Community Living is at `bramptoncaledoncl.ca`
- **Carried as:** Brampton Caledon Community Living (organisation).
- **Correction:** `https://www.bccl.ca/` returns a **"Parked Domain"** placeholder — it is not the agency. The live domain, as published by the Peel Crisis Capacity Network's partner roster, is **https://bramptoncaledoncl.ca/en/**.
- **Confidence:** high on the parked domain (loaded and observed). The live domain is behind bot protection and I could not load it — see BROWSER-NEEDED.

---

## C7. Peel Crisis Capacity Network — we are missing its business-hours line
- **Carried as:** an organisation.
- **Adds:** office-hours line **905-273-4900** (Mon–Fri 9:00am–5:00pm) · after-hours/weekend 24/7 Crisis Support Peel **905-278-9036** · **info@pccn.ca**. Referral may be made by "anyone with consent (self, family member, friend or service provider)".
- **Eligibility as published:** "People and families who have a **developmental diagnosis and/or dual diagnosis** in times of crisis"; serves "children and adults".
- **Cross-check:** the 905-278-9036 crisis number is independently published by ErinoakKids on its /crisis-numbers page, and by another modality as the CMHA Peel Dufferin 24/7 line — three sources, one number.
- **Source:** https://www.pccn.ca/ and https://www.pccn.ca/network-partners/ — both LOADED-OK.
- **Confidence:** high.

---

## C8. Peel spans a THIRD community-index instance we have not named
- **Observation, not yet a data change:** alongside `peelfamilyconnect.cioc.ca` (named in the access facts) there is a **`peel.cioc.ca`** instance carrying Peel agency records (e.g. `peel.cioc.ca/record/CMH0190` = Peel Crisis Capacity Network; `peel.cioc.ca/record/CDR1535` and `/record/BRA0138` = the two ODSP offices). It is a distinct CIOC instance with its own record IDs.
- **Why it matters:** modality 02 owns index-driving, and a second Peel CIOC instance is a second enumerable taxonomy. Flagging to the orchestrator rather than driving it myself (not my modality).
- **Confidence:** medium — observed in search results, instance not itself driven by me.
