import { streamText, type ModelMessage } from "ai";
import {
  anthropic,
  MODEL,
  MAX_OUTPUT_TOKENS,
  THINKING_OFF,
} from "@/lib/anthropic";
import { assembleSystemPrompt, getPromptVersion } from "@/lib/context";
import { detectAreas } from "@/lib/locale";
import { logTurn } from "@/lib/db";

export const runtime = "nodejs";
// Vercel Hobby ceiling. Measured worst case on the golden suite: 26.3s
// (sonnet-5, thinking off) — ~2.3x headroom. For contrast, adaptive thinking at
// the DEFAULT effort (high) put 5 of 48 calls past this limit, peaking at
// 105.6s; blowing it kills the stream mid-answer AND skips the onFinish log
// write. That was high effort specifically, not thinking as such — thinking on
// at `effort: low` is a real, still-untested middle option. See lib/anthropic.ts.
export const maxDuration = 60;

// Model, max tokens, thinking-off and the prefix cache_control all live in
// lib/anthropic.ts — one module both this route and /api/warm import, so the
// runtime config cannot fork between them. The thinking-off rationale and the
// two config bugs that produced it are documented there.
//
// Thinking-off was validated on the full golden suite: 41/44 machine (best of
// any run), proactivity + discovery canaries intact, median latency 14.6s. (That
// number is 41, not the 38 originally reported — three of the six "failures"
// were regex artifacts, recalibrated against the banked run on 2026-08-10. It is
// the bar every later arm is measured against.)
//
// The system prefix is SHARDED: a shared core block plus the slices for whichever
// areas the conversation names, with a cache breakpoint on the core and on the
// last slice (lib/context.ts, lib/locale.ts). Locale is recomputed from the full
// history every request — nothing is stored, and the set only grows.

type ClientMessage = { role: "user" | "assistant"; content: string };

export async function POST(req: Request) {
  const { threadId, messages, sttUsed } = (await req.json()) as {
    threadId: string;
    messages: ClientMessage[];
    sttUsed?: boolean;
  };

  if (!threadId || !Array.isArray(messages) || messages.length === 0) {
    return new Response("Bad request", { status: 400 });
  }

  const areas = detectAreas(messages);
  const system = assembleSystemPrompt(areas);
  const userTurns = messages.filter((m) => m.role === "user");
  const lastUser = userTurns.at(-1)?.content ?? "";
  const turnIndex = userTurns.length - 1;

  const result = streamText({
    model: anthropic(MODEL),
    maxOutputTokens: MAX_OUTPUT_TOKENS,
    providerOptions: THINKING_OFF,
    // The Layer-1 prefix as an ordered block list, each block carrying its own
    // cache_control (see lib/context.ts for the cascade, lib/anthropic.ts for the
    // cacheControl value both this route and /api/warm share).
    system,
    messages: messages as ModelMessage[],
    onFinish: async ({ text, usage, providerMetadata }) => {
      const cacheWrite = providerMetadata?.anthropic?.cacheCreationInputTokens;
      await logTurn({
        threadId,
        turnIndex,
        userText: lastUser,
        assistantText: text,
        model: MODEL,
        promptVersion: getPromptVersion(),
        // Which slices rode along this turn. The cache_read/cache_write sizes in the
        // same row only mean something next to it — a read of ~core with a write of
        // ~slice is the two-breakpoint cascade working, and you cannot tell which
        // slice that was without this column.
        areas: areas.join(",") || null,
        inputTokens: usage?.inputTokens,
        outputTokens: usage?.outputTokens,
        cacheReadTokens: usage?.cachedInputTokens,
        cacheWriteTokens: typeof cacheWrite === "number" ? cacheWrite : undefined,
        sttUsed: Boolean(sttUsed),
      });
    },
  });

  return result.toTextStreamResponse();
}
