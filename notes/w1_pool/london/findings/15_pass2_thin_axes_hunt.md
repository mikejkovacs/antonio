# London — PASS 2 hunt record (seven thin axes)

Finder: pass-2 drilling agent, 2026-08-21.

## ⚠⚠ ROOT-CAUSE FINDING, recorded first because it re-frames the whole pass

My task brief said seven axes produced zero or one candidate row. I checked the register against
the corpus before searching anything, and **the two disagree for a mechanical reason, not a
research reason.**

- `notes/w1_pool/london/london_pool_v2.csv` holds 107 rows. **Exactly 8 (L100–L107) come from
  `08_axes.md` / `08_axes_sub_b.md`**, and all 8 are Indigenous-axis or county-navigator rows.
- `08_axes.md` in fact contains full, six-test-quality candidate blocks for **La ribambelle**
  (francophone), **SWOMFRC** + **National Child and Youth Disability Reimbursement Program**
  (military), **Autism Dog Services** (service dogs), **Social Sexual Awareness Classes /
  Community Living London** (sexuality) and **Community Living London Fee For Service**.
- **None of them reached the register.** Cause, read off `scripts/w1_extract_pool_candidates.py`:
  every one of those headings is `### ⭐ CANDIDATE — <name>`. `clean_name()` first strips the
  `⭐`, then does `re.split(r'\s+[—–]\s+', head)[0]` — which returns **`CANDIDATE`**. The name is
  discarded and the descriptive half kept out. `already_present("CANDIDATE", rows)` then matches
  the token `candidate` against any register row whose rationale text contains the word, and the
  block is suppressed as already carried.
- **This is exactly the failure mode `00_pass2_brief.md` says caused this pass** ("an append that
  dropped 42 of 55 blocks"), recurring in a second file with a second surface. The pass-1 finder
  followed the *brief's prose* ("put the organisation's name first") and still lost the work,
  because it prefixed a status word before the name.

**Consequence for how to read my output:** five of my blocks are RE-VERIFIED RECOVERIES of pass-1
finds, marked as such in `Modality + provenance`. I re-loaded every URL rather than copying, and
I say where the live page now differs. The rest are new.

**Recommended fix, out of scope for me to make:** `clean_name()` should drop a leading
`CANDIDATE` / `NEW` / `LEAD` / `VERIFIED ABSENCE` status token after splitting, and the extractor
should print a per-file count of headings it parsed vs rows it emitted, so a 40-block file
emitting 8 rows is visible at the moment it happens rather than a wave later.

---

## Method for this pass

Order worked: francophone → hospice → DTC/RDSP → food-security → service-dogs → military → sexuality.
Every axis asked twice: **City of London**, and **a Middlesex township**.
Direct URL probing + sitemap/`wp-json`/e-Laws-REST enumeration first; WebSearch only for
disambiguation, always with "Ontario" appended.

---
