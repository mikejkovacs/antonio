# ⚠ W1 — a sourcing-compliance question for the owner

**Raised by a finder that found it, stopped, and said so** (Ottawa pass 3, 2026-08-21). It did the
right thing on every count and the decision above it is not an agent's to make.

## What is verified, and what is not

**Verified directly by the orchestrator, 2026-08-21:**

| host | `robots.txt` | |
|---|---|---|
| **`211ontario.ca`** | `User-agent: ClaudeBot` / `Disallow: /` | read cleanly |
| **`ementalhealth.ca`** | `User-agent: ClaudeBot` / `Disallow: /`, plus `Content-Signal: search=yes, ai-train=no, use=reference` | read cleanly |
| **`esantementale.ca`** | identical to the above | read cleanly |

**NOT verified from here:** `211north.ca`, `211central.ca`, `cneo-nceo.ca` and
`niagara.211centralsouth.ca` all return **HTTP 403 on `robots.txt` itself** to this client. The
finder reports them as carrying the same directive; that is plausible — they are skins over one
backend from one publisher — but **a 403 on `robots.txt` is not evidence of permission**, and it
is not evidence of the directive either. Recorded as unknown rather than assumed in either
direction.

## What the finder did, which is the behaviour to want

On discovering the directive it **stopped further automated enumeration of the 211 family**, did
**not** go looking for an unprotected endpoint behind `211ontario.ca`'s Cloudflare Turnstile, and
**attached an own-site URL to every 211-sourced candidate** so a verifier can confirm each one
first-party. It also flagged that its own requests carried a browser User-Agent, so no directive
addressed to its client had been violated — and raised it anyway.

## Why this is not a small question

The community index is **the single biggest shippable contributor of any modality** measured on
this project (31 finds in one area), and **every area in this wave has swept a 211-family
instance**. So this touches the Ottawa, Durham, Waterloo, London and Niagara registers, and it
touches the method the runbook prescribes.

## The orchestrator's position, pending the owner's

1. **No further automated enumeration of the 211 family in this wave.** Applied now, not pending
   a decision — the cheap, reversible choice is to stop.
2. **The candidates already surfaced are not discarded.** A directory record is a POINTER; the
   six-test bar has always required the stored citation to be **the organisation's own page**, and
   a 211 record was never permitted as the stored URL. So the remediation the finder applied —
   confirm each candidate first-party — is the process the bar already demands, not a workaround.
3. **What that costs:** the index's real value was *discovery by need* (finding bodies whose
   disability hook is in eligibility prose no keyword reaches — measured at 37% in one area and
   **76%** in another). Losing it as a discovery instrument is a genuine recall loss, and the
   honest replacement is the healthline family and the provincial registers, which have their own
   coverage and their own gaps.
4. **`eSanteMentale.ca` was already recorded as unswept-not-empty** for a different reason (a
   CAPTCHA, which is a publisher instruction). The directive is a second, independent reason. It
   stays unswept.

## The question

Whether to keep 211-family records as a **discovery** instrument at all — and if so, on what
basis. That is a decision about how this project sources, not a research question, and it belongs
with the owner.

**Nothing is blocked on it.** The wave proceeds with the healthline platforms, the provincial
registers, municipal sites and the provider-own-site legs, all of which are unaffected.
