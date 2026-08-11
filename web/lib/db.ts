import { neon } from "@neondatabase/serverless";

/**
 * Neon turn-logging. Every completed turn is captured for the refinement loop
 * and the eventual voice fine-tune corpus (see notes/mvp_build_plan.md).
 *
 * Logging must NEVER break the user's reply — every write is wrapped so a DB
 * hiccup degrades to a logged error, not a failed response (reliability first).
 */

export type TurnLog = {
  threadId: string;
  turnIndex: number;
  userText: string;
  assistantText: string;
  model: string;
  promptVersion: string;
  inputTokens?: number;
  outputTokens?: number;
  cacheReadTokens?: number;
  cacheWriteTokens?: number;
  /** Comma-separated area slices attached to this turn's prefix; null = core only. */
  areas?: string | null;
  sttUsed: boolean;
};

let sql: ReturnType<typeof neon> | null = null;

function getSql() {
  if (sql === null) {
    const url = process.env.DATABASE_URL;
    if (!url) throw new Error("DATABASE_URL is not set");
    sql = neon(url);
  }
  return sql;
}

export async function logTurn(t: TurnLog): Promise<void> {
  try {
    await getSql()`
      insert into turns (
        thread_id, turn_index, user_text, assistant_text, model, prompt_version,
        input_tokens, output_tokens, cache_read_tokens, cache_write_tokens, areas, stt_used
      ) values (
        ${t.threadId}, ${t.turnIndex}, ${t.userText}, ${t.assistantText},
        ${t.model}, ${t.promptVersion},
        ${t.inputTokens ?? null}, ${t.outputTokens ?? null},
        ${t.cacheReadTokens ?? null}, ${t.cacheWriteTokens ?? null},
        ${t.areas ?? null}, ${t.sttUsed}
      )
    `;
  } catch (err) {
    console.error("logTurn failed (response was unaffected):", err);
  }
}

/**
 * Aggregate email-share log: how many recipients a conversation was emailed to,
 * never the addresses (privacy by design — see notes/memory). Best-effort, like
 * logTurn: a DB hiccup or missing table must never break the send.
 */
export async function logEmailShare(
  threadId: string,
  recipientCount: number,
): Promise<void> {
  try {
    await getSql()`
      insert into email_shares (thread_id, recipient_count)
      values (${threadId}, ${recipientCount})
    `;
  } catch (err) {
    console.error("logEmailShare failed (send was unaffected):", err);
  }
}

/**
 * Cache-warmer state — a single-row `warmer_state` table (id = 1) that gates the
 * /api/warm keep-alive. The npm scripts (`warmer:on/off/status`, see
 * scripts/warmer.mjs) are the control surface that flips `enabled`; the endpoint
 * only reads it and records the last ping. See notes/cache_warmer_spec.md.
 */
export type WarmerState = {
  enabled: boolean;
  note: string | null;
  lastPingedAt: string | null;
  lastResult: string | null;
  updatedAt: string | null;
};

export async function getWarmerState(): Promise<WarmerState | null> {
  try {
    const rows = (await getSql()`
      select enabled, note, last_pinged_at, last_result, updated_at
      from warmer_state where id = 1
    `) as Array<Record<string, unknown>>;
    const r = rows[0];
    if (!r) return null;
    return {
      enabled: Boolean(r.enabled),
      note: (r.note as string) ?? null,
      lastPingedAt: r.last_pinged_at ? String(r.last_pinged_at) : null,
      lastResult: (r.last_result as string) ?? null,
      updatedAt: r.updated_at ? String(r.updated_at) : null,
    };
  } catch (err) {
    // Table not created yet, or DB hiccup — treat as "off" so the endpoint
    // never spends or errors on an uninitialized warmer.
    console.error("getWarmerState failed (treating as disabled):", err);
    return null;
  }
}

export async function recordWarmPing(result: string): Promise<void> {
  try {
    await getSql()`
      update warmer_state set last_pinged_at = now(), last_result = ${result}
      where id = 1
    `;
  } catch (err) {
    console.error("recordWarmPing failed (warm response unaffected):", err);
  }
}
