import { readFileSync } from "node:fs";
import { join } from "node:path";
import { PREFIX_CACHE_CONTROL } from "@/lib/anthropic";
import { canonicalAreaOrder } from "@/lib/locale";

/**
 * THE RETRIEVAL SEAM (notes/retrieval_design.md §4.2).
 *
 * The served prefix is assembled from a shared CORE plus zero or more AREA SLICES:
 *
 *   [ core                      cache breakpoint 1 — byte-identical for EVERY user ]
 *   [ slice(s), canonical order                                                    ]
 *   [ ...last slice             cache breakpoint 2 — shared by every user in that set ]
 *
 * Two of the four permitted breakpoints, arranged as a cascade of decreasing sharing.
 * Breakpoint matching is hierarchical, so a family in Peel reads the same core entry a
 * family in Simcoe wrote, and pays a write only for their own small slice. That is what
 * makes cost flat in coverage: onboarding a new area costs its own residents a slice and
 * costs everyone else nothing.
 *
 * ORDER IS LOAD-BEARING. Slices concatenate in shard_classify.area_slugs() order,
 * carried here through the generated matcher artifact. Two conversations that resolve to
 * the same set of areas must produce byte-identical prefixes or they stop sharing a cache
 * entry — sorting differently would silently fragment the cache without changing a single
 * answer, which is exactly the kind of regression no golden diff would catch.
 *
 * THE INVARIANT FOR LATER (retrieval_design.md §9): anything per-user — a stored profile,
 * an uploaded document — goes AFTER these blocks, never inside them. One per-user byte
 * ahead of a breakpoint turns a shared entry into a per-user entry and reintroduces the
 * cold-write economics this design exists to avoid.
 *
 * Which areas to attach is decided by lib/locale.ts, not here. This function takes the
 * answer and assembles; an empty list is a complete, correct request (core carries the
 * whole federal/provincial layer).
 */

export type SystemBlock = {
  role: "system";
  content: string;
  providerOptions?: typeof PREFIX_CACHE_CONTROL;
};

const cache = new Map<string, string>();

/** Read a generated artifact out of prompt/, memoised for the life of the lambda. */
function artifact(file: string): string {
  let text = cache.get(file);
  if (text === undefined) {
    text = readFileSync(join(process.cwd(), "prompt", file), "utf8");
    cache.set(file, text);
  }
  return text;
}

function core(): string {
  return artifact("alpha_context_core.txt");
}

function slice(area: string): string | null {
  try {
    return artifact(`alpha_context_slice_${area}.txt`);
  } catch {
    // A slice file that does not ship is a build bug (regenerate_artifacts.sh emits them,
    // sync-prompt.mjs copies them, CI fails on an uncommitted one). Degrade to core-only
    // — a complete federal/provincial answer — rather than 500ing the turn, but say so
    // loudly: silent degradation is how a recall regression hides in plain sight.
    console.error(`[CONTEXT] slice artifact missing for area '${area}' — serving core only`);
    return null;
  }
}

/**
 * The system blocks for this turn: core first, then the requested slices in canonical
 * order, with a cache breakpoint on the core block and on the LAST block.
 */
export function assembleSystemPrompt(areas: string[]): SystemBlock[] {
  const wanted = new Set(areas);
  const texts = canonicalAreaOrder()
    .filter((a) => wanted.has(a))
    .map(slice)
    .filter((t): t is string => t !== null);

  const blocks: SystemBlock[] = [
    { role: "system", content: core(), providerOptions: PREFIX_CACHE_CONTROL },
    ...texts.map((content): SystemBlock => ({ role: "system", content })),
  ];
  blocks[blocks.length - 1].providerOptions = PREFIX_CACHE_CONTROL;
  return blocks;
}

/**
 * Prompt version stamp for turn logging.
 *
 * Both halves are read from the shipped files, so the stamp can't drift from what
 * actually served the turn:
 *   - voice  ← prompt/prompt_version.txt, a sidecar written by
 *              scripts/regenerate_artifacts.sh from alpha_system_prompt.md.
 *              The version changelog lives ABOVE the served sentinel, so it is
 *              deliberately absent from the artifact itself.
 *   - Layer1 ← the schema version line inside the CORE block. The schema overview is
 *              core content (slices are the municipal layer only), so this reads core
 *              specifically rather than "the artifact" — under sharding there is no
 *              longer a single artifact to read it out of.
 *
 * Fixed 2026-08-07: this used to regex `**Version:**` out of the artifact, which matched
 * the DECLINE LANGUAGE TEMPLATES block's "Version: 0.1 (first draft)" — so every logged
 * turn was stamped `voice v0.1 / Layer1 v?` regardless of the real prompt version. Any
 * turn logged before this date has that wrong stamp; read the commit history for the
 * version that was live.
 */
let cachedVersion: string | null = null;

export function getPromptVersion(): string {
  if (cachedVersion === null) {
    let voice = "?";
    try {
      voice = readFileSync(
        join(process.cwd(), "prompt", "prompt_version.txt"),
        "utf8",
      ).trim();
    } catch {
      // Sidecar missing (e.g. an old deploy) — fall through to "?" rather than
      // stamping a number from somewhere else in the artifact.
    }
    const layer1 = core().match(/schema v([0-9.]+)/)?.[1] ?? "?";
    cachedVersion = `voice v${voice} / Layer1 v${layer1}`;
  }
  return cachedVersion;
}
