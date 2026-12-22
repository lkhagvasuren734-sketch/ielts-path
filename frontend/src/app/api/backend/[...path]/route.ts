import { NextRequest, NextResponse } from "next/server";
import {
  BACKEND_URL, backendFetch, clearTokenCookies, clientHeaders, isSameOriginMutation, readTokens, refreshTokens, setTokenCookies,
  type Tokens,
} from "@/lib/server/session";

const MAX_BODY = 10 * 1024 * 1024; // the largest thing a page sends is a speaking recording (8 MB)
const tooLarge = () => NextResponse.json({ error: { code: "too_large", message: "This file is too large.", message_mn: "Файл хэт том байна." } }, { status: 413 });

/** Backend-for-frontend proxy: the browser never sees access or refresh tokens (httpOnly cookies only). */
async function handle(req: NextRequest, { params }: { params: Promise<{ path: string[] }> }) {
  const { path } = await params;
  if (!path.every((p) => /^[A-Za-z0-9_.\-]+$/.test(p)) || path.includes("..")) {
    return NextResponse.json({ error: { code: "bad_path" } }, { status: 400 });
  }
  if (!isSameOriginMutation(req)) return NextResponse.json({ error: { code: "csrf", message: "Security check failed. Reload the page and try again.", message_mn: "Аюулгүй байдлын шалгалт амжилтгүй. Хуудсаа дахин ачаалаад оролдоно уу." } }, { status: 403 });

  const url = `${BACKEND_URL}/${path.join("/")}${req.nextUrl.search}`;
  const hasBody = !["GET", "HEAD"].includes(req.method);
  if (Number(req.headers.get("content-length") ?? 0) > MAX_BODY) return tooLarge();
  const body = hasBody ? await req.arrayBuffer() : undefined;
  if (body && body.byteLength > MAX_BODY) return tooLarge();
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
  const unavailable = (d: { status: number; body: string }) =>
    new NextResponse(d.body, { status: d.status, headers: { "content-type": "application/json", "cache-control": "no-store" } });
  if (!access && refresh) {
    const { tokens, down } = await refreshTokens(refresh, req);
    if (down) return unavailable(down); // keep the sign-in: the API only needs a moment
    renewed = tokens;
    access = renewed?.access_token;
  }
  let r = await send(access);
  if (r.status === 401 && refresh && !renewed) {
    const { tokens, down } = await refreshTokens(refresh, req);
    if (down) return unavailable(down);
    renewed = tokens;
    if (renewed) r = await send(renewed.access_token);
  }

  const res = new NextResponse(r.body, {
    status: r.status,
    headers: {
      "content-type": r.headers.get("content-type") ?? "application/json",
      // Recordings say how long the browser may keep them. Everything else is personal and always fetched again.
      "cache-control": r.ok ? (r.headers.get("cache-control") ?? "no-store") : "no-store",
    },
  });
  if (renewed) setTokenCookies(res, renewed);
  else if (r.status === 401 && refresh) clearTokenCookies(res);
  return res;
}

export { handle as GET, handle as POST, handle as PUT, handle as PATCH, handle as DELETE };
