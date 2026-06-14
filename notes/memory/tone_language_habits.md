---
name: tone-language-habits
description: "Specific word/phrasing habits to avoid in Antonio work — internally AND in user/professional-facing copy. Builds on the caregiver-warm tone but is a concrete do-not-use list plus the 'plain over product-y' rule."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 2486f328-9bbf-4965-83c3-e9191ea5710f
---

Concrete language habits the owner wants built in — not just for end-user copy but as an **internal habit** too (how we write docs and talk about the work), because the domain is disability/caregiving and crass or buzzy phrasing erodes the whole posture.

**Do NOT use:**
- **"double click"** (as in "let's double-click on X") — buzzy/corporate.
- **"carry the weight"** / similar load metaphors — especially near disability; reads as crass.
- **Crass structural framings** like people qualifying through "two doors" — say **"two ways."** Watch for any framing that turns a person's situation into a slick device.
- **Product-marketing words** in plain explainers: e.g. **"calm"**, **"frontier."** This isn't a product brochure; default to plain, direct, human words.
- **"honest" / "honestly" / "to be honest" / "the honest answer"** as a frame or self-descriptor (owner-flagged 2026-06-12). A recurring LLM tic — announcing honesty implies you're *not* the rest of the time; a trustworthy voice never claims it. Just state the thing plainly; the fix is to delete the word, not swap it. (Example: Test 30 opened "here's the honest answer.") **Implemented in prompt v0.7.3** (added to the banned-phrases list) + a universal harness guard; tracked as **VC-4** in `notes/voice_calibration_log.md`. Diagnostic: appeared in 3/26 historical responses (~12%), so a real recurring tic, not a one-off.

**Why:** the way we speak to one caregiver is the way we speak everywhere ([[positioning-doc]]), and the tone is direct + caring + competent, never performative or buzzy ([[caregiver-warm-nurse-tone]]). The owner explicitly asked me to internalize these as a habit, not just apply them on request.

**How to apply:** when drafting ANY Antonio doc or copy (and in conversation about the work), prefer the plainest accurate word; cut corporate/startup register; never let a turn of phrase make a disabled person or their situation a rhetorical prop. Pairs with [[reliability-over-polish]].
