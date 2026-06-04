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
 * Prompt version stamp for turn logging — parsed from the artifact header so it
 * never drifts from the actual prompt/data shipped. Falls back gracefully.
 */
export function getPromptVersion(): string {
  if (cachedVersion === null) {
    const text = loadArtifact();
    const voice = text.match(/\*\*Version:\*\*\s*([0-9.]+)/)?.[1] ?? "?";
    const layer1 = text.match(/Layer 1 v([0-9.]+)/)?.[1] ?? "?";
    cachedVersion = `voice v${voice} / Layer1 v${layer1}`;
  }
  return cachedVersion;
}
