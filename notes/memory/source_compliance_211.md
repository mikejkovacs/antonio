---
name: source-compliance-211
description: The 211 family disallows our crawler; it is no longer a discovery instrument, and what replaced it.
metadata:
  type: project
---

**OWNER DECISION, 2026-08-21 (session W1).** `211ontario.ca` serves `User-agent: ClaudeBot` /
`Disallow: /`. `ementalhealth.ca` and `esantementale.ca` carry the same, plus
`Content-Signal: search=yes, ai-train=no, use=reference`. Four sibling hostnames
(`211north.ca`, `211central.ca`, `cneo-nceo.ca`, `niagara.211centralsouth.ca`) return **403 on
`robots.txt` itself**, so their directives are UNKNOWN — not assumed in either direction.

**Do not automate enumeration of the 211 family, and do not look for an unprotected endpoint
behind their gates.** This binds every future wave, refresh pass and census, not just W1.

**Candidates already surfaced from it are kept**, confirmed FIRST-PARTY on each organisation's
own site — which the six-test bar always required, since a directory record was never permitted
as the stored citation. The index was a POINTER; we simply no longer generate pointers from it.

**The cost is real and must not be quietly absorbed.** The community index was the single biggest
shippable contributor of any modality this project has measured (31 finds in one area). Its
irreplaceable property was **discovery BY NEED** — reaching bodies whose disability hook exists
only in eligibility prose that no keyword search touches, measured at **37% of records in one
area and 76% in another**. **Any absence that would previously have been tested against the index
is weaker, and the dossier must say so.**

**The replacements, all unaffected:** the healthline family (`champlainhealthline.ca` ·
`wwhealthline.ca` · `southwesthealthline.ca` · `centraleasthealthline.ca` · `hnhbhealthline.ca`)
— genuinely separate ASP.NET platforms, finer taxonomies, uncapped taxonomy leaves, zero search
cost; the three provincial registers (`dsontario.ca/funded-services` by county ·
`public-accounts-detailed-schedule-of-payments` · the licensed-residence register); municipal
sites; and the provider-own-site leg.

Full record with the options considered: `notes/w1_robots_compliance.md`. Method rules:
`notes/w1_runbook_items.md` items 78–79. Related: [[landscape-onboarding-runbook-plan]],
[[layer1-comprehensiveness-model]], [[ontario-expansion-prereqs]].
