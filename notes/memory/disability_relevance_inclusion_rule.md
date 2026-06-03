---
name: disability-relevance-inclusion-rule
description: Standing scope rule — only include programs/providers that are disability-specific or clearly disability-relevant for someone with a severe lifelong DD or their caregiver; NOT generic low-income programs with no disability hook.
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 0eb5c8f7-3545-4831-a7ac-395ec7fe5051
---

**Only include a program or provider if it is disability-specific OR clearly disability-relevant** to a person with a severe lifelong developmental disability (Ontario, ≤65) or their caregiver. Do **not** turn the dataset into a generic poverty-benefits directory. Standing rule, set 2026-06-03.

**Why:** The product's value thesis is *disability navigation*, not general low-income navigation. Generic poverty programs dilute that and erode the "this is built for us" trust. (Prompted by the Toronto pass, where Rent Bank / Emergency Energy Fund / Hardship Fund — all generic low-income, all excluding ODSP — had been added; they were trimmed.)

**How to apply (the test):**
- **Income-based ≠ out of scope.** Many in-scope programs are income-gated with no disability gate (Fair Pass, Welcome Policy, RGI/Access to Housing, COHB) — they stay because they have a *real disability connection* (transit for a non-driver, the affordability lever for adapted recreation, accessible-unit housing, supported independent living).
- **The discriminator is a genuine disability hook**, one of: a disability gate; OW/ODSP-gating (our population); a specific disability-relevant use (accessibility, transit-for-non-drivers, supported independent living, a documented high-need area like DD dental access); or it serves the caregiver *in their caregiving role* — NOT merely because the caregiver is also low-income.
- **Generic low-income programs with no disability hook do NOT ship as standalone rows** (e.g. a rent bank / hardship fund that any low-income renter uses and that excludes ODSP). If such a program matters for *routing* (steering the household correctly), keep that as **interaction knowledge only**, not a program row — as done with Toronto's emergency-help routing split ([[cmsm-city-program-split]]).
- Providers: in scope if DD-specific, or included specifically for their disability-benefit work (e.g. a community legal clinic kept for ODSP/OW appeals, not generic legal aid).

Formalised as runbook §2.12. Relates to [[v1-population-bounds]], [[reliability-over-polish]], [[model-programs-full-depth]].
</content>
