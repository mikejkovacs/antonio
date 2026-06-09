export const runtime = "nodejs";
export const maxDuration = 60;

/**
 * Voice-to-text INPUT. Faithful transcription only — no cleanup, no
 * filler-removal, no restructuring. The rambly, emotional spoken version IS the
 * signal we want (see memory: voice-input-mvp-priority). We hand Whisper the
 * audio and return exactly what it heard.
 *
 * We call Groq's REST endpoint directly rather than the AI SDK's
 * `experimental_transcribe`. The SDK re-detects the audio format from the raw
 * bytes and ignores any hint we pass — and its `audio/mp4` byte-signature
 * expects `ftyp` at offset 0, whereas real MP4/M4A (what Safari's MediaRecorder
 * produces on both iOS and desktop) starts with a 4-byte box-size *then* `ftyp`.
 * The SDK therefore mislabels Safari audio as `audio/wav`, and Groq rejects it.
 * Going direct lets us name the file from the browser's own MIME type, so every
 * recorder format (Chrome/Firefox webm/ogg, Safari mp4) transcribes correctly.
 */

const GROQ_URL = "https://api.groq.com/openai/v1/audio/transcriptions";
const GROQ_MODEL = "whisper-large-v3";

// Map the MediaRecorder MIME type to a file extension Groq recognizes. Groq
// supports: flac, mp3, mp4, mpeg, mpga, m4a, ogg, opus, wav, webm.
const MIME_EXT: Record<string, string> = {
  "audio/webm": "webm",
  "audio/ogg": "ogg",
  "audio/mp4": "m4a",
  "audio/aac": "m4a",
  "audio/mpeg": "mp3",
  "audio/mp3": "mp3",
  "audio/wav": "wav",
  "audio/x-wav": "wav",
  "audio/flac": "flac",
};

export async function POST(req: Request) {
  const form = await req.formData();
  const file = form.get("audio");

  if (!(file instanceof File)) {
    return Response.json({ error: "No audio provided" }, { status: 400 });
  }

  const apiKey = process.env.GROQ_API_KEY;
  if (!apiKey) {
    console.error("transcribe: GROQ_API_KEY not set");
    return Response.json({ error: "Transcription unavailable" }, { status: 500 });
  }

  // Prefer the browser's reported MIME type; the client also sends it as a
  // field in case the multipart Content-Type gets stripped in transit.
  const reported =
    (typeof form.get("mimeType") === "string" && (form.get("mimeType") as string)) ||
    file.type ||
    "audio/webm";
  const mime = reported.split(";")[0].trim().toLowerCase();
  const ext = MIME_EXT[mime] ?? "webm";

  try {
    const groqForm = new FormData();
    groqForm.append("model", GROQ_MODEL);
    // Faithful transcription: no `prompt`, no post-processing.
    groqForm.append("file", file, `speech.${ext}`);

    const res = await fetch(GROQ_URL, {
      method: "POST",
      headers: { Authorization: `Bearer ${apiKey}` },
      body: groqForm,
    });

    if (!res.ok) {
      const detail = await res.text();
      console.error(`transcribe: groq ${res.status} (mime=${mime} ext=${ext}):`, detail.slice(0, 300));
      return Response.json({ error: "Transcription failed" }, { status: 502 });
    }

    const data = (await res.json()) as { text?: string };
    return Response.json({ text: data.text ?? "" });
  } catch (err) {
    console.error("transcribe failed:", err);
    return Response.json({ error: "Transcription failed" }, { status: 502 });
  }
}
