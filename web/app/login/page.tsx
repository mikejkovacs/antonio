"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";

export default function LoginPage() {
  const router = useRouter();
  const [passphrase, setPassphrase] = useState("");
  const [error, setError] = useState(false);
  const [busy, setBusy] = useState(false);

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    setBusy(true);
    setError(false);
    const res = await fetch("/api/login", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ passphrase }),
    });
    setBusy(false);
    if (res.ok) {
      router.replace("/");
      router.refresh();
    } else {
      setError(true);
    }
  }

  return (
    <main className="flex min-h-dvh items-center justify-center p-6">
      <form
        onSubmit={submit}
        className="w-full max-w-sm rounded-2xl border border-border bg-surface p-8 shadow-sm"
      >
        <h1 className="text-xl font-semibold text-fg">Antonio</h1>
        <p className="mt-2 text-sm text-muted">
          Enter the passphrase to continue.
        </p>
        <input
          type="password"
          value={passphrase}
          onChange={(e) => setPassphrase(e.target.value)}
          autoFocus
          className="mt-5 w-full rounded-lg border border-border bg-bg px-3 py-2 text-fg outline-none focus:border-accent"
          placeholder="Passphrase"
        />
        {error && (
          <p className="mt-3 text-sm text-red-700">
            That passphrase didn&apos;t work. Try again.
          </p>
        )}
        <button
          type="submit"
          disabled={busy || passphrase.length === 0}
          className="mt-5 w-full rounded-lg bg-accent px-4 py-2 font-medium text-white disabled:opacity-50"
        >
          {busy ? "Checking…" : "Continue"}
        </button>
      </form>
    </main>
  );
}
