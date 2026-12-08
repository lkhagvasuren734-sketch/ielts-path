import { NextRequest, NextResponse } from "next/server";
import {
  BACKEND_URL, backendFetch, clearTokenCookies, clientHeaders, isSameOriginMutation, readTokens, setTokenCookies, type Tokens,
} from "@/lib/server/session";

const ACTIONS = new Set(["login", "register", "google", "logout"]);

export async function POST(req: NextRequest, { params }: { params: Promise<{ action: string }> }) {
  const { action } = await params;
  if (!ACTIONS.has(action)) return NextResponse.json({ error: { code: "not_found" } }, { status: 404 });
  if (!isSameOriginMutation(req)) return NextResponse.json({ error: { code: "csrf", message: "Security check failed. Reload the page and try again.", message_mn: "Аюулгүй байдлын шалгалт амжилтгүй. Хуудсаа дахин ачаалаад оролдоно уу." } }, { status: 403 });

  if (action === "logout") {
    const { refresh } = await readTokens();
    if (refresh) {
      await backendFetch(`${BACKEND_URL}/auth/logout`, {
        method: "POST", headers: { "content-type": "application/json" },
        body: JSON.stringify({ refresh_token: refresh }), cache: "no-store",
      }).catch(() => undefined);
    }
    const res = NextResponse.json({ ok: true });
    clearTokenCookies(res);
    return res;
  }

  const body = await req.text();
  const r = await backendFetch(`${BACKEND_URL}/auth/${action}`, {
    method: "POST", headers: { "content-type": "application/json", ...clientHeaders(req) }, body, cache: "no-store",
  });
  const data = await r.json().catch(() => ({}));
  if (!r.ok) return NextResponse.json(data, { status: r.status });
  const res = NextResponse.json({ ok: true });
  setTokenCookies(res, data as Tokens);
  return res;
}
