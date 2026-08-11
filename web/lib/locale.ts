import { readFileSync } from "node:fs";
import { join } from "node:path";

/**
 * LOCALE ROUTING — the runtime half (see notes/retrieval_design.md §4.3).
 *
 * Decides which area slices ride along with the core block this turn. It is the only
 * "retrieval decision" in the system, and it is deliberately the dumbest one that works:
 * a word-boundary match against a token table generated from geography_crosswalk by
 * scripts/build_locale_matcher.py. No model call, no embedding, no state.
 *
 * STATELESS BY DESIGN. The area set is recomputed from the full conversation on every
 * request, never stored. Conversation history only grows, and the per-turn contributions
 * below are monotone, so the attached set only ever grows too — the slice is sticky
 * without anything having to remember it. That matters for cost: a set that could shrink
 * would swap the cached prefix mid-conversation and pay a fresh write for nothing.
 *
 * WHY ASSISTANT TURNS COUNT, AND WHY THEY COUNT LESS. The prompt asks the model to bridge
 * a locale it is told ("the Region of Peel, which Mississauga is part of"), so the reply
 * is often where an area name first appears in an unambiguous form — that is the sentence
 * that resolves a user's bare "York". But the core block also carries the COVERAGE INDEX,
 * which lists every covered area and its municipalities, so an answer to "which areas do
 * you cover?" enumerates all six; and a clarifying question ("York Region, or the York
 * neighbourhood in Toronto?") names two. Counting those the same way would attach every
 * slice on the strength of the model's own boilerplate. So: an assistant turn counts only
 * when it names exactly ONE area. A bridge names one. An enumeration names several and
 * contributes nothing.
 *
 * User turns carry no such cap — a family that names two areas (care receiver and
 * caregiver in different towns; "would we get more in Halton?") means it, and the slice
 * set is a set precisely so that case works (retrieval_design.md §9, amendment 1).
 */

type MatcherArtifact = {
  area_slugs: string[];
  tokens: Record<string, string>;
};

export type ConversationTurn = { role: "user" | "assistant"; content: string };

let artifact: MatcherArtifact | null = null;
let tokenPattern: RegExp | null = null;

function load(): MatcherArtifact {
  if (artifact === null) {
    artifact = JSON.parse(
      readFileSync(join(process.cwd(), "prompt", "locale_matcher.json"), "utf8"),
    ) as MatcherArtifact;
  }
  return artifact;
}

/**
 * The comparison form, identical to normalize() in scripts/build_locale_matcher.py:
 * lowercase, apostrophes dropped, hyphens/slashes to spaces, whitespace collapsed. The
 * two implementations are held together by scripts/check_locale_parity.py, which runs
 * both over the same fixtures — a silent divergence here would route a real family to
 * the wrong slice.
 */
export function normalize(text: string): string {
  return text
    .replace(/['’]/g, "")
    .replace(/[‐-―\-\/]+/g, " ")
    .replace(/\s+/g, " ")
    .trim()
    .toLowerCase();
}

function pattern(): RegExp {
  if (tokenPattern === null) {
    // Longest token first so "Churchill Meadows" matches as itself and cannot also fire
    // the (excluded, but the principle holds generally) "Churchill" token, and so
    // "York Region" wins over any shorter prefix at the same position.
    const tokens = Object.keys(load().tokens).sort(
      (a, b) => b.length - a.length || a.localeCompare(b),
    );
    const alternation = tokens.map((t) => t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).join("|");
    tokenPattern = new RegExp(`\\b(?:${alternation})\\b`, "g");
  }
  return tokenPattern;
}

/**
 * The canonical slice order — shard_classify.area_slugs(), carried through the generated
 * artifact. Every consumer orders by this, so the same set of areas always produces the
 * same prefix bytes and therefore the same cache entry.
 */
export function canonicalAreaOrder(): string[] {
  return load().area_slugs;
}

/** Every covered area named in one piece of text, in canonical slice order. */
export function areasInText(text: string): string[] {
  const { tokens, area_slugs } = load();
  const found = new Set<string>();
  const rx = pattern();
  rx.lastIndex = 0;
  for (const m of normalize(text).matchAll(rx)) {
    const slug = tokens[m[0]];
    if (slug) found.add(slug);
  }
  return area_slugs.filter((s) => found.has(s));
}

/**
 * The slices to attach for a conversation. Canonical order — the same order
 * shard_classify.area_slugs() emits, which is the order the seam concatenates in. Two
 * conversations that resolve to the same set therefore produce byte-identical prefixes
 * and share one cache entry; a different order would fragment them.
 */
export function detectAreas(turns: ConversationTurn[]): string[] {
  const { area_slugs } = load();
  const found = new Set<string>();
  for (const turn of turns) {
    const areas = areasInText(turn.content ?? "");
    if (turn.role === "assistant" && areas.length !== 1) continue; // enumeration, not a bridge
    for (const a of areas) found.add(a);
  }
  return area_slugs.filter((s) => found.has(s));
}
