---
name: voice-input-mvp-priority
description: "Voice-to-text INPUT (speak → transcript → text field → send) is an MVP requirement, ranked above even the web URL — because people disclose more detail/emotion speaking than typing."
metadata: 
  node_type: memory
  type: project
  originSessionId: 34f161e1-edd6-4ad4-9983-0f774caedb38
---

Decided 2026-06-03 while scoping the Phase-1 chat surface.

**The requirement:** voice-to-text *input only* — the user taps a button, speaks their situation, it becomes text in the input field, and then sends as a normal text turn. **NOT** full audio/voice-to-voice conversation (no spoken replies). Explicitly in scope for the MVP.

**Why (the owner's rationale, worth preserving):** people are far more **forthcoming with detail and emotion when speaking**; when typing, they get terse and "just want to get it done." Richer input → better context for the model → better answers, and it surfaces the affective reality of the caregiver's situation. The owner ranks voice input so highly they'd **prioritize it even over the web URL** if forced to choose.

**How to apply:**
- Treat voice-to-text as a first-class MVP feature, not a nice-to-have. It directly serves the [[caregiver-warm-nurse-tone]] and trust goals — meeting a tired/overwhelmed caregiver where talking is easier than typing.
- Build decision still open: transcription method (browser-native Web Speech API = zero infra/cost but spotty on Safari/iOS where many caregivers are on phones; vs server-side STT = reliable cross-device but adds a non-Anthropic vendor, cost, and an audio-upload privacy surface). Note even Chrome's Web Speech API sends audio to Google — so "on-device privacy" is not automatic; relevant to the trust promise.
- Because input is voice-driven, the captured training data (see [[shareability-as-design-driver]] logging) will include spoken-then-transcribed turns — richer and more emotional than typed corpora; good for the eventual voice fine-tune.

Related: [[shareability-as-design-driver]] (the other Phase-1 surface requirement), [[mvp-definition]], [[mvp-validation-criteria]].
