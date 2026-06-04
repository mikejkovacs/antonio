"use client";

import { useEffect, useRef, useState } from "react";

type Message = { role: "user" | "assistant"; content: string };

const THREAD_KEY = "antonio_thread_id";

export default function Chat() {
  const [threadId, setThreadId] = useState<string>("");
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [sending, setSending] = useState(false);
  const [recording, setRecording] = useState(false);
  const [transcribing, setTranscribing] = useState(false);
  const sttUsedRef = useRef(false);
  const recorderRef = useRef<MediaRecorder | null>(null);
  const chunksRef = useRef<Blob[]>([]);
  const scrollRef = useRef<HTMLDivElement | null>(null);

  // Stable per-thread id, persisted across reloads (no accounts in alpha).
  useEffect(() => {
    let id = localStorage.getItem(THREAD_KEY);
    if (!id) {
      id = crypto.randomUUID();
      localStorage.setItem(THREAD_KEY, id);
    }
    setThreadId(id);
  }, []);

  useEffect(() => {
    scrollRef.current?.scrollTo({ top: scrollRef.current.scrollHeight, behavior: "smooth" });
  }, [messages]);

  async function send() {
    const text = input.trim();
    if (!text || sending || !threadId) return;

    const sttUsed = sttUsedRef.current;
    const next: Message[] = [...messages, { role: "user", content: text }];
    setMessages([...next, { role: "assistant", content: "" }]);
    setInput("");
    sttUsedRef.current = false;
    setSending(true);

    try {
      const res = await fetch("/api/chat", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ threadId, messages: next, sttUsed }),
      });

      if (!res.ok || !res.body) {
        throw new Error(`chat failed: ${res.status}`);
      }

      const reader = res.body.getReader();
      const decoder = new TextDecoder();
      let acc = "";
      for (;;) {
        const { done, value } = await reader.read();
        if (done) break;
        acc += decoder.decode(value, { stream: true });
        setMessages((prev) => {
          const copy = [...prev];
          copy[copy.length - 1] = { role: "assistant", content: acc };
          return copy;
        });
      }
    } catch (err) {
      console.error(err);
      setMessages((prev) => {
        const copy = [...prev];
        copy[copy.length - 1] = {
          role: "assistant",
          content:
            "Something went wrong reaching me just now. Give it another try in a moment.",
        };
        return copy;
      });
    } finally {
      setSending(false);
    }
  }

  async function toggleMic() {
    if (recording) {
      recorderRef.current?.stop();
      return;
    }
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      const recorder = new MediaRecorder(stream);
      chunksRef.current = [];
      recorder.ondataavailable = (e) => {
        if (e.data.size > 0) chunksRef.current.push(e.data);
      };
      recorder.onstop = async () => {
        stream.getTracks().forEach((t) => t.stop());
        setRecording(false);
        const blob = new Blob(chunksRef.current, {
          type: recorder.mimeType || "audio/webm",
        });
        if (blob.size === 0) return;
        setTranscribing(true);
        try {
          const fd = new FormData();
          fd.append("audio", blob, "speech");
          const res = await fetch("/api/transcribe", { method: "POST", body: fd });
          const data = await res.json();
          if (data.text) {
            setInput((prev) => (prev ? `${prev} ${data.text}` : data.text));
            sttUsedRef.current = true;
          }
        } catch (err) {
          console.error("transcription failed", err);
        } finally {
          setTranscribing(false);
        }
      };
      recorderRef.current = recorder;
      recorder.start();
      setRecording(true);
    } catch (err) {
      console.error("mic unavailable", err);
    }
  }

  return (
    <main className="mx-auto flex min-h-dvh max-w-2xl flex-col px-4">
      <header className="py-5">
        <h1 className="text-lg font-semibold text-fg">Antonio</h1>
        <p className="text-sm text-muted">
          A calm guide to Ontario disability supports. Tell me about your
          situation — type it, or tap the mic and just talk.
        </p>
      </header>

      <div ref={scrollRef} className="flex-1 space-y-4 overflow-y-auto pb-4">
        {messages.length === 0 && (
          <p className="mt-8 text-center text-sm text-muted">
            What are you trying to sort out? Take your time.
          </p>
        )}
        {messages.map((m, i) => (
          <div
            key={i}
            className={m.role === "user" ? "flex justify-end" : "flex justify-start"}
          >
            <div
              className={
                m.role === "user"
                  ? "max-w-[85%] whitespace-pre-wrap rounded-2xl bg-accent px-4 py-2.5 text-white"
                  : "max-w-[90%] whitespace-pre-wrap rounded-2xl border border-border bg-surface px-4 py-2.5 text-fg"
              }
            >
              {m.content || (m.role === "assistant" && sending ? "…" : "")}
            </div>
          </div>
        ))}
      </div>

      <div className="sticky bottom-0 bg-bg pb-4 pt-2">
        <div className="flex items-end gap-2 rounded-2xl border border-border bg-surface p-2">
          <textarea
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                send();
              }
            }}
            rows={1}
            placeholder={transcribing ? "Transcribing…" : "Type or tap the mic…"}
            className="max-h-40 flex-1 resize-none bg-transparent px-2 py-2 text-fg outline-none"
          />
          <button
            type="button"
            onClick={toggleMic}
            disabled={transcribing}
            aria-label={recording ? "Stop recording" : "Start recording"}
            title={recording ? "Stop recording" : "Speak"}
            className={
              recording
                ? "rounded-full bg-red-600 px-3 py-2 text-white"
                : "rounded-full border border-border px-3 py-2 text-accent disabled:opacity-50"
            }
          >
            {recording ? "■" : "🎙"}
          </button>
          <button
            type="button"
            onClick={send}
            disabled={sending || input.trim().length === 0}
            className="rounded-full bg-accent px-4 py-2 font-medium text-white disabled:opacity-50"
          >
            Send
          </button>
        </div>
      </div>
    </main>
  );
}
