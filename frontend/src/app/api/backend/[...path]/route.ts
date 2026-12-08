import { NextRequest, NextResponse } from "next/server";
import {
  BACKEND_URL, backendFetch, clearTokenCookies, clientHeaders, isSameOriginMutation, readTokens, refreshTokens, setTokenCookies,
  type Tokens,
} from "@/lib/server/session";

/** Backend-for-frontend proxy: the browser never sees access or refresh tokens (httpOnly cookies only). */
async function handle(req: NextRequest, { params }: { params: Promise<{ path: string[] }> }) {
  const { path } = await params;
  if (!path.every((p) => /^[A-Za-z0-9_.\-]+$/.test(p)) || path.includes("..")) {
    return NextResponse.json({ error: { code: "bad_path" } }, { status: 400 });
  }
  if (!isSameOriginMutation(req)) return NextResponse.json({ error: { code: "csrf", message: "Security check failed. Reload the page and try again.", message_mn: "Аюулгүй байдлын шалгалт амжилтгүй. Хуудсаа дахин ачаалаад оролдоно уу." } }, { status: 403 });

  const url = `${BACKEND_URL}/${path.join("/")}${req.nextUrl.search}`;
  const hasBody = !["GET", "HEAD"].includes(req.method);
  const body = hasBody ? await req.arrayBuffer() : undefined;
  const ct = req.headers.get("content-type");

  const send = (access?: string) =>
    backendFetch(url, {
      method: req.method,
      headers: {
        ...(ct ? { "content-type": ct } : {}),
        ...(access ? { authorization: `Bearer ${access}` } : {}),
        ...clientHeaders(req),
      },
      body,
      cache: "no-store",
    });

  let { access, refresh } = await readTokens();
  let renewed: Tokens | null = null;
  if (!access && refresh) {
    renewed = await refreshTokens(refresh, req);
    access = renewed?.access_token;
  }
  let r = await send(access);
  if (r.status === 401 && refresh && !renewed) {
    renewed = await refreshTokens(refresh, req);
    if (renewed) r = await send(renewed.access_token);
  }

  const res = new NextResponse(r.body, {
    status: r.status,
    headers: { "content-type": r.headers.get("content-type") ?? "application/json" },
  });
  if (renewed) setTokenCookies(res, renewed);
  else if (r.status === 401 && refresh) clearTokenCookies(res);
  return res;
}

export { handle as GET, handle as POST, handle as PUT, handle as PATCH, handle as DELETE };
