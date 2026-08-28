# ⛔ BLOCKING DECISION: the geography spine has no place for a First Nation

Surfaced by London authoring batch 1, 2026-08-28. **This is a modelling decision, not a data gap,
and it is the owner's call.**

## What is blocked

**Munsee-Delaware Nation** and **Oneida Nation of the Thames** both **run their own Ontario Works
offices**, and Oneida runs a parallel home-care system. Verified: `data/geography_crosswalk.csv`
carries **no row for either**, and the only First-Nation-shaped name in all 414 rows is "Thames
Centre" — a township.

This is the standing axis checklist's own named trap: *"a First Nation may administer its own
social assistance, so 'social assistance here is delivered by the region' is simply wrong for its
residents."*

## Why it cannot just be added

`validate_data.check_geography_against_authority` requires **every** crosswalk municipality to
appear in the MMAH authority snapshot, spelled as the province spells it, in the service area the
province puts it in. A First Nation is **not an MMAH municipality**, so a row for one fails
validation — by design, because that check is what stops a wave inventing a town.

The spine is built on the province's municipal list. A First Nation is a different kind of thing,
and the question is what the spine should represent.

## What was shipped instead, and why it is not good enough

The authoring agent shipped both rows with **all nine London-area municipalities as a retrieval
key only**, `geography_type=custom`, and summaries that open by stating the row is **not** a
County or City service. Its reasoning, which I agree with: an empty locale field makes the
ODSP-discretionary-benefits correction invisible to the family who needs it, and naming
neighbouring townships would read as *"Munsee is part of Southwest Middlesex"*.

It is the least-bad option and it is still wrong: **the rows are reachable only by accident**, and
a resident of either Nation asking about Ontario Works gets an answer keyed to municipalities they
do not live in.

## The options

1. **Add an exemption to the authority check** — a declared list of non-municipal spine entries
   (First Nations, and later unorganised territories), each with its own reason. Smallest change;
   makes the spine mean "places a person can be", not "MMAH municipalities".
2. **A separate spine table** for First Nations, joined at match time. Cleanest conceptually,
   largest change, and it touches the locale matcher and `shard_classify`.
3. **Ship W1 without them**, with the retrieval-key workaround and an explicit note. Cheapest, and
   it leaves two communities' residents getting an answer that is wrong about who serves them.

⚠ **This is not London-only.** Ontario has 133 First Nations, and any future area containing one
hits the same wall. Six Nations of the Grand River sits beside two areas this project already
serves.

**Recommendation: option 1 for W1** — a declared exemption list is small, honest, and states in
code why each entry is not an MMAH municipality. Option 2 is the right long-term shape and should
not be attempted inside a wave that is already at the authoring stage.
