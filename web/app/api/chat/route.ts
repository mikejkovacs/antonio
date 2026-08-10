import { createAnthropic } from "@ai-sdk/anthropic";
import { streamText, type ModelMessage } from "ai";
import { assembleSystemPrompt, getPromptVersion } from "@/lib/context";
import { logTurn } from "@/lib/db";

export const runtime = "nodejs";
// Vercel Hobby ceiling. Measured worst case on the golden suite: 26.3s
// (sonnet-5, thinking off) — ~2.3x headroom. For contrast, adaptive thinking at
// the DEFAULT effort (high) put 5 of 48 calls past this limit, peaking at
// 105.6s; blowing it kills the stream mid-answer AND skips the onFinish log
// write. That was high effort specifically, not thinking as such — thinking on
// at `effort: low` is a real, still-untested middle option. See THINKING below.
export const maxDuration = 60;

// Kept in lockstep with scripts/run_golden_tests.py (same model, same max tokens,
// same thinking mode) so the golden suite grades the exact configuration that
// serves real caregivers — the clean-eval rule.
const MODEL = "claude-sonnet-5";
const MAX_OUTPUT_TOKENS = 16000;

// Thinking is OFF, stated explicitly. Two reasons it must never be left to the
// model default:
//   1. The default FLIPPED between generations — omitting `thinking` meant OFF
//      on claude-opus-4-8 but ADAPTIVE on claude-sonnet-5. Leaving it unset is
//      what silently turned thinking on during the swap.
//   2. With adaptive thinking on, ~70% of output tokens were private reasoning
//      and 5 of 48 golden calls ran past this route's 60s maxDuration — which
//      kills the function mid-stream, truncating the answer AND skipping the
//      onFinish log write. Measured 2026-08-07.
// Thinking-off was validated on the full golden suite: 38/44 machine (best of
// any run), proactivity + discovery canaries intact, median latency 14.6s.
//
// HOW it is set matters. `providerOptions.anthropic.thinking` does NOT work on
// @ai-sdk/anthropic v3: the provider only forwards `thinking` when it is
// *enabled* (legacy budget_tokens-era behaviour) and silently DROPS
// {type:"disabled"} — so the request goes out with no `thinking` field, which
// on sonnet-5 means ADAPTIVE. Verified by inspecting the outgoing request body:
// v3 sends `thinking: undefined`, v4.0.36 sends `{"type":"disabled"}`.
// That silent drop shipped thinking-ON to production on 2026-08-10 and
// truncated real answers at the 60s ceiling.
//
// Until the provider is upgraded to v4 (a major bump touching streaming +
// caching + providerMetadata — deserves its own verification pass), we set the
// field on the wire ourselves. Explicit, and independent of provider version:
// if a future v4 upgrade also sets it, this writes the identical value.
const THINKING = { type: "disabled" } as const;

const anthropic = createAnthropic({
  fetch: async (url, init) => {
    if (init?.body && typeof init.body === "string") {
      try {
        const body = JSON.parse(init.body);
        body.thinking = THINKING;
        init = { ...init, body: JSON.stringify(body) };
      } catch {
        // Non-JSON body: leave untouched rather than break the request.
      }
    }
    return fetch(url, init);
  },
});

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

  const systemText = assembleSystemPrompt();
  const userTurns = messages.filter((m) => m.role === "user");
  const lastUser = userTurns.at(-1)?.content ?? "";
  const turnIndex = userTurns.length - 1;

  const result = streamText({
    model: anthropic(MODEL),
    maxOutputTokens: MAX_OUTPUT_TOKENS,
    // The ~233K Layer-1 prefix, marked for prompt caching. The same prefix is
    // sent on every turn for EVERY user (shared, identical prefix), so one
    // person's question keeps it warm for everyone. ttl '1h' (vs the 5m
    // default) means intermittent testers who come back within the hour hit the
    // cache (~$0.13) instead of paying cold (~$1.37) — the dominant cost lever
    // for sparse feedback traffic. 1h cache is GA (no beta header needed).
    system: {
      role: "system",
      content: systemText,
      providerOptions: {
        anthropic: { cacheControl: { type: "ephemeral", ttl: "1h" } },
      },
    },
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
