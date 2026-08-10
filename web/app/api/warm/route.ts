import { generateText } from "ai";
import {
  anthropic,
  MODEL,
  PREFIX_CACHE_CONTROL,
  THINKING_OFF,
} from "@/lib/anthropic";
import { assembleSystemPrompt } from "@/lib/context";
import { getWarmerState, recordWarmPing } from "@/lib/db";

export const runtime = "nodejs";
export const maxDuration = 60;

/**
 * Cache keep-alive. A scheduled external pinger (cron-job.org) hits this every
 * ~50 min so the shared 212K system-prefix cache never goes cold during a
 * testing window — keeping every user's FIRST response snappy (no cold-write
 * wait) and avoiding scattered ~$2.15 cold writes. See notes/cache_warmer_spec.md
 * and notes/cost_of_delivery.md.
 *
 * Gated by the `warmer_state.enabled` flag (flipped via `npm run warmer:on/off`):
 * when off, this no-ops and spends $0. Protected by a shared WARM_TOKEN so it
 * can't be used to trigger paid calls.
 *
 * The model call is byte-identical to /api/chat's system block — enforced now by
 * both routes importing the same model id, thinking mode and `cacheControl` from
 * lib/anthropic.ts rather than each declaring its own — so it refreshes the SAME
 * cache entry every real turn reads (cache entries are model-scoped, and the
 * prefix must match byte for byte). We run it non-streaming with maxOutputTokens: 1
 * — the cache is written/refreshed during prefill regardless of output, so this
 * costs a cache read (~$0.11 warm) or write (~$2.12 cold) plus ~1 output token.
 */
export async function GET(req: Request) {
  const expected = process.env.WARM_TOKEN;
  if (!expected) {
    return Response.json(
      { ok: false, error: "WARM_TOKEN not configured" },
      { status: 500 },
    );
  }
  const token = new URL(req.url).searchParams.get("token");
  if (token !== expected) {
    return Response.json({ ok: false, error: "unauthorized" }, { status: 401 });
  }

  const state = await getWarmerState();
  if (!state?.enabled) {
    // Off (or not yet initialized) → do nothing, $0.
    return Response.json({
      ok: true,
      warmed: false,
      reason: state ? "disabled" : "uninitialized",
    });
  }

  try {
    const systemText = assembleSystemPrompt();
    const { usage, providerMetadata } = await generateText({
      model: anthropic(MODEL),
      system: {
        role: "system",
        content: systemText,
        providerOptions: PREFIX_CACHE_CONTROL,
      },
      messages: [{ role: "user", content: "warm" }],
      providerOptions: THINKING_OFF,
      maxOutputTokens: 1,
    });

    const read = usage?.cachedInputTokens ?? 0;
    const writeMeta = providerMetadata?.anthropic?.cacheCreationInputTokens;
    const write = typeof writeMeta === "number" ? writeMeta : 0;
    const hit = read > 0 ? "read" : write > 0 ? "write" : "miss";
    await recordWarmPing(`warmed (${hit}; read=${read} write=${write})`);

    return Response.json({
      ok: true,
      warmed: true,
      cache: hit,
      cacheReadTokens: read,
      cacheWriteTokens: write,
    });
  } catch (err) {
    console.error("warm call failed:", err);
    await recordWarmPing(
      `error: ${err instanceof Error ? err.message : String(err)}`,
    );
    return Response.json(
      { ok: false, warmed: false, error: "warm call failed" },
      { status: 500 },
    );
  }
}
