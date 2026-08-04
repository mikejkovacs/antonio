---
name: url_freshness_bot_block_false_negatives
description: In URL freshness sweeps, a curl/WebFetch 404-or-refused on a gov/portal host is often bot-blocking, not a dead link — confirm in a real browser before repointing.
metadata:
  type: feedback
---

During any Layer 1 URL sweep / freshness pass, do NOT repoint a URL on an automated failure alone. Datacenter-IP requests (this env's `curl`, WebFetch) get **connection-refused / 404 / 403 from WAF/Cloudflare-protected government and third-party portals even when the site is perfectly live for real users**. This session hit it twice with near-misses on LIVE URLs: **AccessOAP** (`accessoap.ca` — refused curl + WebFetch + in-app browser, but a real-Chrome screenshot showed the working site) and the **King CAP application form** (`forms.king.ca/Forms/FORM-COM-153` — "unreachable" to curl, but WebFetch confirmed a working e-signature form). Both would have been wrongly "fixed."

**Why:** trusting the automated signal repoints a correct, action-proximate URL to a worse landing page (or deletes a working form link) — a silent quality regression that the freshness pass is supposed to PREVENT.

**How to apply:** (1) Triage a URL sweep into hard-broken vs suspicious — genuine `404` with browser headers from an ontario.ca/municipal host is usually real; `000`/refused/`403` from canada.ca, AccessOAP, Salesforce/Civikit portals (`forms.*`, `enrichking.ca`), and Halton/YSSN hosts is usually bot-blocking. (2) Before repointing a suspicious one, confirm in the **real Chrome (`mcp__claude-in-chrome__*`, residential IP)** or via **WebFetch** (independent infra) — the fastest tiebreak is often just asking the owner to open it. (3) When you keep a URL that fails automated checks, leave a store-only `notes` flag saying so ("live; 404s to curl/automated checks — bot-block not a dead link; do not repoint on an automated 404 alone"). Extends [[layer-one-freshness-commitment]]; the [[chrome-mcp-for-canada-ca]] block is the canonical example. Real-browser check mirrors the caution in [[data-integrity-guard]].
