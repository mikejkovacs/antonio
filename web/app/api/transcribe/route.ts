import { groq } from "@ai-sdk/groq";
import { experimental_transcribe as transcribe } from "ai";

export const runtime = "nodejs";
export const maxDuration = 60;

/**
 * Voice-to-text INPUT. Faithful transcription only — no cleanup, no
 * filler-removal, no restructuring. The rambly, emotional spoken version IS the
 * signal we want (see memory: voice-input-mvp-priority). We hand Whisper the
 * audio and return exactly what it heard.
 */
export async function POST(req: Request) {
  const form = await req.formData();
  const file = form.get("audio");

  if (!(file instanceof File)) {
    return Response.json({ error: "No audio provided" }, { status: 400 });
  }

  try {
    const audio = new Uint8Array(await file.arrayBuffer());
    const { text } = await transcribe({
      model: groq.transcription("whisper-large-v3"),
      audio,
    });
    return Response.json({ text });
  } catch (err) {
    console.error("transcribe failed:", err);
    return Response.json({ error: "Transcription failed" }, { status: 502 });
  }
}
