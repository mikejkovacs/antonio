import { readFileSync } from "node:fs";
import { join as joinPath } from "node:path";

/**
 * LOCALE ROUTING — the runtime half (see notes/retrieval_design.md §4.3).
 *
 * Decides which area slices ride along with the core block this turn, and — since session
 * S1 — what to TELL the turn when no slice can be attached. It is the only "retrieval
 * decision" in the system, and it is deliberately the dumbest one that works: a
 * word-boundary match against a token table generated from geography_crosswalk by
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
 * is often where an area name first appears in an unambiguous form. But the core block also
 * carries the COVERAGE INDEX, which lists every covered area and its municipalities, so an
 * answer to "which areas do you cover?" enumerates all six; and a clarifying question names
 * several. Counting those the same way would attach every slice on the strength of the
 * model's own boilerplate. So: an assistant turn counts only when it names exactly ONE
 * area. A bridge names one. An enumeration names several and contributes nothing.
 *
 * User turns carry no such cap — a family that names two areas (care receiver and
 * caregiver in different towns; "would we get more in Halton?") means it, and the slice
 * set is a set precisely so that case works (retrieval_design.md §9, amendment 1).
 *
 * THREE THINGS A PLACE NAME CAN BE (S1, 2026-08-14)
 *   1. a COVERED area          -> attach its slice, say nothing
 *   2. an Ontario municipality we RECOGNISE but do not serve -> attach nothing, and say so
 *   3. AMBIGUOUS between places -> attach nothing, and ask NAMING THE PLACES
 * Before S1 only (1) existed, so a dropped or unknown token was indistinguishable from a
 * family who had mentioned no location at all — the model was told nothing either way and
 * had no way to tell "we do not cover Kenora" from "you have not told me where you live".
 * The spine exists to separate those, and detectLocale() is where that separation is spent.
 *
 * WHERE THE SIGNAL GOES — THE CASCADE INVARIANT. The signal is PER-REQUEST content and must
 * ride in the MESSAGE STREAM, after the cached blocks; never in or ahead of the core/slice
 * prefix. One per-request byte ahead of a cache breakpoint turns an entry every user in the
 * province shares into a per-user entry. See app/api/chat/route.ts, which appends it to the
 * last user message, and lib/context.ts for the cascade it must not disturb.
 */

type MatcherArtifact = {
  cue_required?: Record<string, string>;
  area_slugs: string[];
  tokens: Record<string, string>;
  uncovered_tokens: string[];
  excluded_ambiguous: Record<string, string[]>;
  places: Record<string, string[]>;
  fuzzy: {
    min_token_chars: number;
    propose: number;
    attach: number;
    runner_up_gap: number;
    max_words: number;
  };
};

export type ConversationTurn = { role: "user" | "assistant"; content: string };

/**
 * What the matcher concluded. `areas` is what lib/context.ts assembles; `signal` is a
 * single plain line for the message stream, or null when there is nothing worth saying —
 * which is the common case, both when a slice attached and when the family simply has not
 * mentioned where they live yet. The prompt already handles "no locale stated"; spending
 * bytes to repeat it every turn would buy nothing.
 */
export type LocaleResult = { areas: string[]; signal: string | null };

let artifact: MatcherArtifact | null = null;
let tokenPattern: RegExp | null = null;
let fuzzyPool: string[] | null = null;

function load(): MatcherArtifact {
  if (artifact === null) {
    artifact = JSON.parse(
      readFileSync(joinPath(process.cwd(), "prompt", "locale_matcher.json"), "utf8"),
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

/** Every matchable token: covered, recognised-but-unserved, and ambiguous alike. */
function allTokens(): string[] {
  const a = load();
  return [...Object.keys(a.tokens), ...a.uncovered_tokens, ...Object.keys(a.excluded_ambiguous)];
}

function pattern(): RegExp {
  if (tokenPattern === null) {
    // Longest token first, so the most SPECIFIC name wins wherever two overlap. That is
    // what keeps "Churchill Meadows" from also firing "Churchill" — and, since S1, what
    // keeps a Northumberland family who writes "Hamilton Township" out of the City of
    // Hamilton's slice. Served-beats-unserved is a rule about one token claimed by two
    // places, not a licence for a shorter covered name to swallow a longer unserved one.
    const tokens = allTokens().sort((a, b) => b.length - a.length || a.localeCompare(b));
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

/** Every token this text names, longest-first, in order of appearance. */
function bare(s: string): string {
  return s.replace(/[^a-z0-9]/g, "");
}

/** The same span with only its outer punctuation removed, for quoting back to the model. */
function trim(s: string): string {
  return s.replace(/^[^a-z0-9]+|[^a-z0-9]+$/g, "");
}

/** Levenshtein distance. Small strings only; two rolling rows. */
function editDistance(a: string, b: string): number {
  let prev = Array.from({ length: b.length + 1 }, (_, i) => i);
  for (let i = 1; i <= a.length; i++) {
    const row = [i];
    for (let j = 1; j <= b.length; j++) {
      row[j] = Math.min(
        prev[j] + 1,
        row[j - 1] + 1,
        prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1),
      );
    }
    prev = row;
  }
  return prev[b.length];
}

/**
 * Similarity on the SPACE-STRIPPED forms, which is the whole trick for speech-to-text.
 * Transcription splits and rejoins proper nouns more often than it gets the letters wrong —
 * "Tyandaga" arrives as "Ty and Daga", "Penetanguishene" as "Penny Tang wishing" — so
 * comparing without word boundaries turns a mangling that looks catastrophic into an edit
 * or two.
 */
function similarity(a: string, b: string): number {
  const x = bare(a);
  const y = bare(b);
  if (!x.length || !y.length) return 0;
  return 1 - editDistance(x, y) / Math.max(x.length, y.length);
}

function pool(): string[] {
  if (fuzzyPool === null) {
    const min = load().fuzzy.min_token_chars;
    fuzzyPool = allTokens().filter((t) => bare(t).length >= min);
  }
  return fuzzyPool;
}

type FuzzyHit = { token: string; score: number; runnerUp: number; wrote: string };

/**
 * Words a place name follows. The fuzzy pass only looks at spans sitting where a location
 * goes — "we live IN Missisaga", "NEAR Bramton" — or at a turn short enough to be a bare
 * answer to "which municipality are you in?".
 *
 * This is not decoration; it is the second half of the false-attach guard, and a negative
 * fixture is why it exists. "The waiting list is the barrier" scores 0.86 against Barrie:
 * numerically a good near miss, and completely wrong. No threshold separates those two —
 * "Missisaga" scores LOWER, at 0.82 — because the difference is not spelling, it is that
 * one of them is in a place-name position and the other is a noun in a sentence. Raising
 * the threshold to exclude "barrier" would throw away the real mangling with it.
 */
const PLACE_CUES = new Set([
  "in", "at", "near", "from", "outside", "around", "by", "to", "into", "toward", "towards",
  "live", "lives", "lived", "living", "moved", "moving", "reside", "resides", "residing",
  "of",
]);
const BARE_ANSWER_MAX_WORDS = 3;

/**
 * Is the token at `start` where a place name goes? Either it follows a place cue
 * ("in", "near", "we live in"…) or it opens a short bare answer. This is the test the fuzzy
 * path has always applied; since 2026-08-17 the exact path shares it.
 */
function inPlacePosition(norm: string, start: number): boolean {
  const before = norm.slice(0, start).split(/\s+/).filter(Boolean);
  if (before.length === 0) {
    return norm.split(/\s+/).filter(Boolean).length <= BARE_ANSWER_MAX_WORDS;
  }
  return PLACE_CUES.has(bare(before[before.length - 1]));
}

/**
 * Every token this text names, longest-first, in order of appearance.
 *
 * CUE-GATED TOKENS are the exception: a bare name that is also an ordinary word or a common
 * personal name ("Maple", "Scott", "Rugby") counts only in a place position. Without this the
 * exact path fires on prose — "we tapped the maple trees" attached York's slice — and the old
 * answer was to delete the name outright, which cost a Maple family their own local tier in
 * order to stop somebody else's maple syrup. "I live in Maple" and "we tapped the maple trees"
 * are trivially different; we simply were not making the distinction.
 */
function tokensInText(text: string): string[] {
  const rx = pattern();
  rx.lastIndex = 0;
  const cueRequired = load().cue_required ?? {};
  const norm = normalize(text);
  const out: string[] = [];
  for (const m of norm.matchAll(rx)) {
    const tok = m[0];
    if (tok in cueRequired && !inPlacePosition(norm, m.index ?? 0)) continue;
    out.push(tok);
  }
  return out;
}

/** Every covered area named in one piece of text, in canonical slice order. */
export function areasInText(text: string): string[] {
  const { tokens, area_slugs } = load();
  const found = new Set<string>();
  for (const t of tokensInText(text)) {
    const slug = tokens[t];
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

// ── fuzzy matching for voice ────────────────────────────────────────────────────────

/**
 * The fuzzy comparison form: letters and digits only. Exact matching uses word boundaries,
 * so punctuation never reaches it; fuzzy compares raw spans of what the family wrote, where
 * a trailing full stop is three percentage points of similarity and the difference between
 * asking a useful question and saying nothing.
 */


/**
 * The best near-miss in one piece of text, or null. Only ever called when EXACT matching
 * found nothing at all, which is both where it is useful and what keeps it cheap: a normal
 * turn never runs it.
 */
function bestFuzzy(text: string): FuzzyHit | null {
  const { fuzzy } = load();
  const words = normalize(text).split(" ").filter(Boolean);
  const candidates = pool();
  let best: FuzzyHit | null = null;

  for (let n = 1; n <= fuzzy.max_words; n++) {
    for (let i = 0; i + n <= words.length; i++) {
      const inPlacePosition =
        (i > 0 && PLACE_CUES.has(bare(words[i - 1]))) ||
        (i === 0 && words.length <= BARE_ANSWER_MAX_WORDS);
      if (!inPlacePosition) continue;
      const phrase = words.slice(i, i + n).join(" ");
      const wrote = bare(phrase);
      if (wrote.length < fuzzy.min_token_chars) continue;
      let top = 0;
      let second = 0;
      let topToken = "";
      for (const t of candidates) {
        // Length gate first: nothing outside a few edits can clear the threshold, and
        // skipping on a subtraction is far cheaper than computing the distance.
        const tl = bare(t).length;
        if (Math.abs(tl - wrote.length) > Math.max(2, Math.round(wrote.length * 0.25))) continue;
        const s = similarity(phrase, t);
        if (s > top) {
          second = top;
          top = s;
          topToken = t;
        } else if (s > second) {
          second = s;
        }
      }
      if (top >= fuzzy.propose && (best === null || top > best.score)) {
        best = { token: topToken, score: top, runnerUp: second, wrote: trim(phrase) };
      }
    }
  }
  return best;
}

// ── the signal ──────────────────────────────────────────────────────────────────────

function placeList(tokens: string[]): string[] {
  const { places } = load();
  const out: string[] = [];
  for (const t of tokens) for (const p of places[t] ?? []) if (!out.includes(p)) out.push(p);
  return out;
}

function joinPlaces(parts: string[]): string {
  if (parts.length <= 1) return parts[0] ?? "";
  return parts.slice(0, -1).join("; ") + "; or " + parts[parts.length - 1];
}

const PREAMBLE = "[Location note — from the system, not from the family. ";
const NO_LOCAL_NAMING =
  "No slice is attached for that place, so you hold NO local data for it: name no local " +
  "program, organization, office, phone number or address for it, including one you recall " +
  "from general knowledge. Naming the place to ASK about it is right; naming its programs is not. ";

const ANSWER_FIRST =
  "Answer the federal and provincial question fully FIRST, then ask this in the same message.]";

/**
 * Everything the turn needs: which slices to attach, and the one thing worth saying about
 * a locale that could not be attached.
 */
export function detectLocale(turns: ConversationTurn[]): LocaleResult {
  const a = load();
  const areas = detectAreas(turns);
  if (areas.length) return { areas, signal: null };

  // Nothing attached. Look at what the family actually wrote, most recent turn first —
  // the current turn is what they are asking about now.
  const userTurns = turns.filter((t) => t.role === "user");
  for (let i = userTurns.length - 1; i >= 0; i--) {
    const text = userTurns[i].content ?? "";
    const named = tokensInText(text);

    const ambiguous = named.filter((t) => t in a.excluded_ambiguous);
    if (ambiguous.length) {
      return {
        areas,
        signal:
          PREAMBLE +
          `"${ambiguous[0]}" names more than one place in Ontario: ` +
          `${joinPlaces(placeList([ambiguous[0]]))}. Ask which one they mean by NAMING the places, ` +
          `never by asking which region they are in. ` +
          NO_LOCAL_NAMING +
          ANSWER_FIRST,
      };
    }

    const unserved = named.filter((t) => !(t in a.tokens));
    if (unserved.length) {
      return {
        areas,
        signal:
          PREAMBLE +
          `they have named ${joinPlaces(placeList(unserved))}. That is a real Ontario ` +
          `municipality, and you have NO local tier for it — no municipal programs, no local ` +
          `organizations, no local geography. Say so plainly, answer the federal and ` +
          `provincial layer in full, and route locally by TYPE plus the provincial front ` +
          `door. Never invent a local program, office or phone number for it.]`,
      };
    }
  }

  // Still nothing exact. Try the current turn for a mangled name — this is the voice case.
  const last = userTurns.at(-1)?.content ?? "";
  const hit = bestFuzzy(last);
  if (hit) {
    const named = joinPlaces(placeList([hit.token]));
    const clear = hit.score >= a.fuzzy.attach && hit.score - hit.runnerUp >= a.fuzzy.runner_up_gap;
    const slug = a.tokens[hit.token];
    if (clear && slug) {
      // The one case fuzzy is allowed to act on: a single candidate well clear of the field.
      return { areas: [slug], signal: null };
    }
    return {
      areas,
      signal:
        PREAMBLE +
        `"${hit.wrote}" is not a place name we recognise, but it is close to ` +
        `${named}. This may be a speech-to-text mangling. ASK whether that is what they ` +
        `meant — do not assume it. ` +
        NO_LOCAL_NAMING +
        ANSWER_FIRST,
    };
  }

  return { areas, signal: null };
}
