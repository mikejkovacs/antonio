# PEEL — CORRECTIONS FROM FINDER 10 (axes 3, 4, 5)

Run date 2026-08-19. Five corrections, ordered by how badly a row would break without them.
Full evidence in `10_axes345_hunt.md`; structured records 8, 9, 11 in `10_axes345_extract.md`.

---

## C1 ⚑ Langar Seva Meal & Support Services (`CDR1679`) — eligibility, catchment AND route are all wrong as carried
**Source:** `https://www.centralwesthealthline.ca/displayService.aspx?id=166572` — LOADED-OK (curl 200,
65,580 bytes). The carried version comes from the thinner `snipeel.ca` record (orchestrator §24a).

| field | carried | actual (verbatim) |
|---|---|---|
| eligibility | "cannot cook due to complex medical issues" | *"Services are available to all individuals who are: • unable to cook due to a serious health issue **and** • are living at home, **and** • have no support from family, **and** • **are able to direct their own dietary needs**"* |
| catchment | "Durham, Peel, Toronto, York and parts of Halton" | *"Brampton, Mississauga, Oakville, North York, Toronto, Etobicoke, Scarborough, Woodbridge, Markham, Union Ville"* — **Durham absent; Caledon NOT served** |
| route | "Registration by phone or Google Form" | *"A referral from a **registered health practitioner is required**; our staff will also conduct a final assessment"* — **a family cannot self-refer** |

**Why each matters.**
1. ⚠ ***"Able to direct their own dietary needs"* is the same exclusion-clause class as Peel Cheshire
   Homes' *"must clearly direct own services"*** — it excludes anyone requiring substitute decision-making,
   i.e. a large part of the DD population. **This is now the THIRD measured instance in Peel alone.**
   Recommend it become a standing check: *does this record contain a self-direction clause?*
2. Telling a Caledon family to call Langar Seva is a wrong answer.
3. Telling a family to self-register is a wrong answer that costs them the service.

**Upside:** the conjunctive *"and"* test (serious health issue AND unable to cook AND no family support)
is a genuine functional-impairment gate, not chronic illness alone — which **resolves the orchestrator's
own scope doubt**. **Disposition: NEEDS-VERIFICATION → SHIP, with the corrected fields.**

---

## C2 ⚑ Silent Voice Canada Inc has RENAMED to **Deaf Services Canada** (affects `P136`)
- `https://silentvoice.ca/` → **301 Moved Permanently** → `https://www.deafservices.ca/` — LOADED-OK
  (349,030 bytes), **© Copyright 2026**.
- **Identity proven the right way:** charitable registration **`107980625 RR0001`** is identical across
  both identities. Not a name-similarity inference.
- *"Deaf Services Canada is a Catholic Charities agency supported by ShareLife."* Now also serving Alberta.
- **Live Peel presence, independently dated:** currently hiring an Employment Support Specialist,
  *"One each in **Peel** & York"*.
- Old deep links are dead under the new site: `silentvoice.ca/category/sv/tax-clinic/` → **404**;
  `deafservices.ca/deaf-adult-services` → **404**.

**The defect worth recording beyond the rename:** `www.snipeel.ca/record/CDR0072` was **fully updated
29 Jan 2026** and still publishes **the retired name and the retired URL**. **A freshness date on a
directory record is evidence that someone looked, not that the identity is current** — which matters for
any trust rule keyed to `last_verified_date`. Same half-applied-rename class the pool has measured
before, landing on the agency the critic flagged as missing from the specialist Deaf directory (§3.5).

⚠ **A trap I nearly propagated, recorded so nobody repeats it:** a search summariser reported this
agency's address as *"75 Watline Avenue, Unit #103, Mississauga"*. **That is CDRCP's address — the
directory's own page footer** — not the agency's, which is **60 St. Clair Ave E, Suite 400, Toronto**.
Identical error class to orchestrator §20.

---

## C3 ⚑ Finder 09's axis-5 absence line is a NODE-COVERAGE ARTEFACT — narrowed, not withdrawn
**The claim** (`09_axes_hunt.md`): *"across 4 food nodes on 2 instances … no other food program states a
disability eligibility gate"*, from nodes **10572 · 10978 · 10719**.
**Four food nodes it never opened exist**, and every axis-5 find came from them:
**10107 Meal Delivery Services** (18 CW / 14 MH) · **10901 Frozen Meals** · **10933 Shopping and Grocery
Assistance** (26 / 23) · **10172 Dietitian Services**.
**Six** Peel-serving records state a disability gate in their own eligibility field (Brampton MOW ·
Good Neighbour Project GTA · Sai Dham · Central Registry · Ste Louise Outreach · Seva Malton's homebound
delivery stream) — **and Sai Dham was inside 09's OWN node 10572**, triaged past by name.
**The axis verdict survives** — Peel's food-BANK layer really is generic low-income = routing knowledge
— **but "only VON" is false.**
**The generalisable rule: in the food category the disability hook is almost never on the food, it is on
the DELIVERY.** Recommend the runbook adopt *"Meal Delivery Services"* and *"Shopping and Grocery
Assistance"* as standing food-axis node names for every area.

---

## C4 Finder 09's axis-4 local-layer absence — REFUTED IN PART
**The claim:** *"no Peel CVITP host, legal clinic or **DS agency** advertises a disability stream."*
**Deaf Services Canada (formerly Silent Voice) does** — *"free Tax Clinic every spring for low income
families"* in **Deaf Adult Services**, delivered *"in an American Sign Language (ASL) environment"*,
Areas Served *"Greater Toronto Area - including Peel Region ; **Peel Region**"* (Peel named twice).
The clinic's own means test is generic low-income, **but the ASL delivery IS the disability
accommodation**, and under the standing rule that is disability-specific help, not generic CVITP.
**The remainder of 09's absence HOLDS** (no DTC clinic, no RDSP navigation session, no disability-streamed
CVITP host), and it is now better evidenced: `CDR1536` RDSP's own body states *"You can open an RDSP at a
**local bank**"*, contact 1-800-959-8281, Service Level (40) Federal Government.
**Disposition: the find is NEEDS-VERIFICATION** — the agency is Toronto-located and the clinic's delivery
location is unpublished.

---

## C5 Caledon Meals on Wheels — hot-meal fee
Carried as **$8**. `centralwesthealthline.ca/displayService.aspx?id=111935` states **"Hot Meal $8.80"**.
Frozen $5–$8 confirmed. All other carried fields verified verbatim (minced form, special diets,
self-referral/agency/hospital/physician route, Caledon + Orangeville, frozen meals Caledon only).

---

## C6 (method) `snipeel.ca` requires the `www.` prefix
`https://snipeel.ca/…` → **connection failure, exit 000, 0 bytes** — not a 403, not a 404, on both the
bare host and `bresults.asp`. **`https://www.snipeel.ca/…` → 200** with the full interface, `CMID`,
`GHID` and `window.cioc_results_count` exactly as `00_orchestrator_browser.md` §13 records.
**Every other member of the Peel CIOC family answers on its bare host and this one does not.** A missing
subdomain is indistinguishable from a dead host in a curl log. One line in the runbook prevents a false
"index unreachable" claim — it cost this run one wasted BROWSER-NEEDED entry.

---

## C7 (method) A healthline **302** means "wrong instance", not "dead record"
8 of my record fetches returned **HTTP 302 with a 178-byte body** from `centralwesthealthline.ca` because
the record lives only on `mississaugahaltonhealthline.ca`. **An agent treating 302 as a dead record would
silently under-count Mississauga by exactly the records that matter.** Refetch the id on the other
instance before concluding anything.

---

## C8 (method) An agency host that 403s to `curl` may render fine under WebFetch
`peelbehaviouralservices.ca` returns a **75,193-byte WAF interstitial on every path** to plain `curl`,
including `/`. **WebFetch got the full page** — and that page carries **axis 3's entire answer**, four
programmes that exist in no index anywhere. Sub-agent A hit the same wall on the same host (`curl` *and*
`r.jina.ai` both 403) and also got through with WebFetch.
**Rule: when an agency host 403s to `curl`, try WebFetch before recording anything.** This is
`[[url-freshness-bot-block-false-negatives]]` extended from "a dead link" to "a whole missing programme
layer". Contrast **`bramptoncaledoncl.ca`**, where Cloudflare bot-verification defeated curl, r.jina.ai
*and* a rendering browser — **record that one as fetch-blocked, NOT as an absence.**
