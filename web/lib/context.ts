import { readFileSync } from "node:fs";
import { join } from "node:path";

/**
 * THE RETRIEVAL SEAM.
 *
 * Today: returns the entire rendered Layer-1 artifact (full in-context mode).
 * The whole landscape lives in the ~212K-token cached prefix; the model sees
 * everything and reasons across it directly. No retrieval, no embedding.
 *
 * Later (see ../../retrieval_design.md): this function becomes the place where
 * we select only the slice of Layer 1 the query touches — retrieve programs by
 * relevance, always-include the small reasoning data (interactions, diagnoses,
 * decline templates, schema overview), and assemble a smaller prefix. Callers
 * (the /api/chat route) do not change: they ask this function for the system
 * prompt and mark it for caching. Retrieval drops in behind this signature.
 */

let cachedPrompt: string | null = null;
let cachedVersion: string | null = null;

function loadArtifact(): string {
  if (cachedPrompt === null) {
    // The artifact is a committed copy synced from the repo-root canonical file
    // via `npm run sync-prompt`. It is generated, never hand-edited.
    cachedPrompt = readFileSync(
      join(process.cwd(), "prompt", "alpha_context_compact.txt"),
      "utf8",
    );
  }
  return cachedPrompt;
}

/**
 * The system prompt to send this turn. Future signature will accept the user
 * query + conversation so retrieval can scope the slice; today it is constant.
 */
export function assembleSystemPrompt(): string {
  return loadArtifact();
}

/**
 * Prompt version stamp for turn logging.
 *
 * Both halves are read from the shipped files, so the stamp can't drift from
 * what actually served the turn:
 *   - voice  ← prompt/prompt_version.txt, a sidecar written by
 *              scripts/regenerate_artifacts.sh from alpha_system_prompt.md.
 *              The version changelog lives ABOVE the served sentinel, so it is
 *              deliberately absent from the artifact itself.
 *   - Layer1 ← the schema version line inside the artifact.
 *
 * Fixed 2026-08-07: this used to regex `**Version:**` out of the artifact,
 * which matched the DECLINE LANGUAGE TEMPLATES block's "Version: 0.1 (first
 * draft)" — so every logged turn was stamped `voice v0.1 / Layer1 v?`
 * regardless of the real prompt version. Any turn logged before this date has
 * that wrong stamp; read the commit history for the version that was live.
 */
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
    const layer1 = loadArtifact().match(/schema v([0-9.]+)/)?.[1] ?? "?";
    cachedVersion = `voice v${voice} / Layer1 v${layer1}`;
  }
  return cachedVersion;
}
