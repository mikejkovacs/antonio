---
name: shareability-as-design-driver
description: "The Phase-1 demo surface must be a forwardable hosted link, not a local/CLI demo — caregiver-to-caregiver forwarding is itself a validation signal we want to capture."
metadata: 
  node_type: memory
  type: project
  originSessionId: 34f161e1-edd6-4ad4-9983-0f774caedb38
---

Decided while choosing the Phase-1 chat surface (2026-06-03). The product owner ruled out a terminal CLI ("caregivers will think they're looking at Chinese") and reframed the requirement beyond "local web demo": the surface must be something you can **send to people you can't meet in person**, and — the key part — something **they can forward to a friend**.

The interaction the owner explicitly wants to *hear*: *"Wow, this is way better than I expected — I'm going to send it to a friend of mine who has a disabled child."* That word-of-mouth forward is treated as a first-class signal, not just a distribution mechanism.

**Why:** it's the most honest read on Discovery + Trust at once (see [[mvp-validation-criteria]]) — an unprompted forward means the answer landed hard enough to be worth a caregiver's social capital. It also fits the [[positioning-doc]] "speak to one person" voice: if one person feels truly spoken to, they pass it on.

**How to apply:**
- Phase-1 surface ⇒ **hosted, shareable URL** (forwardable), not local-only and not CLI. This forces a thin backend (the API key can't live in a browser) + a deployment + light access-gating + cost/abuse bounds + a privacy stance for sensitive caregiver input.
- Instrument so forwarding is *visible* (e.g. per-recipient link tokens / session origin) — we want to detect and hear about the forward, per the signal above.
- Don't lose this when scoping the build: speed-to-first-caregiver matters, but the local/CLI shortcut defeats the forwarding signal, so it's a false economy here.

Status: surface still under discussion with the owner (hosting model, gating, privacy, sharing affordance). Prompt-caching on the ~212K system prefix is already decided IN for the shell (see [[golden-run-cost-forecasting]]).
