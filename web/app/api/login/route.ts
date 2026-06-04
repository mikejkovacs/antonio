import { cookies } from "next/headers";
import { AUTH_COOKIE, checkPassphrase, expectedToken } from "@/lib/auth";

export const runtime = "nodejs";

export async function POST(req: Request) {
  const { passphrase } = (await req.json()) as { passphrase?: string };

  if (!passphrase || !checkPassphrase(passphrase)) {
    return Response.json({ ok: false }, { status: 401 });
  }

  const jar = await cookies();
  jar.set(AUTH_COOKIE, await expectedToken(), {
    httpOnly: true,
    secure: process.env.NODE_ENV === "production",
    sameSite: "lax",
    path: "/",
    maxAge: 60 * 60 * 24 * 30, // 30 days
  });

  return Response.json({ ok: true });
}
