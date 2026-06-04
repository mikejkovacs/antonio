/**
 * Single shared-passphrase gate. On success we set an httpOnly cookie whose
 * value is the SHA-256 of the passphrase; middleware re-derives the expected
 * value and compares. Uses Web Crypto (globalThis.crypto.subtle) so the same
 * code runs in both the Node route handlers and the Edge middleware.
 *
 * This is alpha-grade access control (one shared secret), deliberately minimal
 * per the scope decision — not per-user auth.
 */

export const AUTH_COOKIE = "antonio_auth";

async function sha256Hex(input: string): Promise<string> {
  const data = new TextEncoder().encode(input);
  const digest = await crypto.subtle.digest("SHA-256", data);
  return Array.from(new Uint8Array(digest))
    .map((b) => b.toString(16).padStart(2, "0"))
    .join("");
}

/** The cookie value a valid session should carry. */
export async function expectedToken(): Promise<string> {
  const pass = process.env.APP_PASSPHRASE ?? "";
  return sha256Hex(`antonio:${pass}`);
}

/** Constant-time string compare (avoids early-exit timing leaks). */
export function safeEqual(a: string, b: string): boolean {
  if (a.length !== b.length) return false;
  let diff = 0;
  for (let i = 0; i < a.length; i++) diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return diff === 0;
}

/** Check a submitted passphrase against APP_PASSPHRASE. */
export function checkPassphrase(input: string): boolean {
  const pass = process.env.APP_PASSPHRASE ?? "";
  if (!pass) return false;
  return safeEqual(input, pass);
}

/** Validate a cookie token against the expected value. */
export async function isValidToken(token: string | undefined): Promise<boolean> {
  if (!token) return false;
  return safeEqual(token, await expectedToken());
}
