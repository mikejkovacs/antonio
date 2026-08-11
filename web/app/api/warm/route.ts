import { generateText } from "ai";
import { anthropic, MODEL, THINKING_OFF } from "@/lib/anthropic";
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
 * The model call is byte-identical to /api/chat's system blocks — enforced now by
 * both routes importing the same model id, thinking mode and `cacheControl` from
 * lib/anthropic.ts, and the same assembleSystemPrompt() from lib/context.ts, rather
 * than each declaring its own — so it refreshes the SAME cache entry every real turn
 * reads (cache entries are model-scoped, and the prefix must match byte for byte).
 * We run it non-streaming with maxOutputTokens: 1 — the cache is written/refreshed
 * during prefill regardless of output, so this costs a cache read or write plus ~1
 * output token.
 *
 * SHARDING: it warms the CORE block only (`assembleSystemPrompt([])`), which is the
 * right target — core is ~67% of the prefix and is the one entry every conversation
 * reads regardless of locale. It deliberately does NOT enumerate slices: warming six
 * slices would pay six writes to save a per-area write that costs ~4-8% of a prefix.
 * If that ever changes, it must go through assembleSystemPrompt() with the same
 * canonical ordering, or the warmer writes an entry real turns never read.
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
    const { usage, providerMetadata } = await generateText({
      model: anthropic(MODEL),
      system: assembleSystemPrompt([]),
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
