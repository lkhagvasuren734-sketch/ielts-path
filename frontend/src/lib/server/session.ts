import "server-only";
import { cookies } from "next/headers";
import { NextRequest, NextResponse } from "next/server";

function backendUrl(raw = process.env.BACKEND_URL ?? "http://localhost:8000/api/v1") {
  let u = raw.trim().replace(/\/+$/, "");
  if (!/^https?:\/\//.test(u)) u = `https://${u}`; // a bare host name (e.g. from a hosting provider)
  if (!u.endsWith("/api/v1")) u = `${u}/api/v1`;
  return u;
}
export const BACKEND_URL = backendUrl();

/** Fetch the API; if it can't be reached, answer with a clear JSON error instead of crashing the route. */
export async function backendFetch(url: string, init: RequestInit): Promise<Response> {
  try {
    return await fetch(url, init);
  } catch (e) {
    console.error(`API unreachable at ${BACKEND_URL}:`, e);
    return Response.json({ error: {
      code: "api_unreachable",
      message: "Can't reach the server right now. If the site was asleep, wait a minute and try again.",
      message_mn: "Сервертэй холбогдож чадсангүй. Сайт унтаа байсан бол 1 минут хүлээгээд дахин оролдоно уу.",
    } }, { status: 502 });
  }
}
const ACCESS = "ip_at";
const REFRESH = "ip_rt";
const secure = process.env.NODE_ENV === "production";

export type Tokens = { access_token: string; refresh_token: string; expires_in: number };

export function setTokenCookies(res: NextResponse, t: Tokens) {
  res.cookies.set(ACCESS, t.access_token, { httpOnly: true, secure, sameSite: "lax", path: "/", maxAge: t.expires_in });
  res.cookies.set(REFRESH, t.refresh_token, {
    httpOnly: true, secure, sameSite: "lax", path: "/api", maxAge: 60 * 60 * 24 * 30,
  });
}

export function clearTokenCookies(res: NextResponse) {
  res.cookies.set(ACCESS, "", { httpOnly: true, secure, sameSite: "lax", path: "/", maxAge: 0 });
  res.cookies.set(REFRESH, "", { httpOnly: true, secure, sameSite: "lax", path: "/api", maxAge: 0 });
}

export async function readTokens() {
  const c = await cookies();
  return { access: c.get(ACCESS)?.value, refresh: c.get(REFRESH)?.value };
}

/** Mutating requests must come from our own pages: same Origin + custom header (blocks CSRF). */
export function isSameOriginMutation(req: NextRequest): boolean {
  if (["GET", "HEAD", "OPTIONS"].includes(req.method)) return true;
  if (req.headers.get("x-ielts-csrf") !== "1") return false;
  const origin = req.headers.get("origin");
  if (!origin) return true;
  const host = req.headers.get("x-forwarded-host") ?? req.headers.get("host");
  try {
    return new URL(origin).host === host;
  } catch {
    return false;
  }
}

export function clientHeaders(req: NextRequest): Record<string, string> {
  const h: Record<string, string> = {};
  const ua = req.headers.get("user-agent");
  if (ua) h["user-agent"] = ua;
  const fwd = req.headers.get("x-forwarded-for");
  if (fwd) h["x-forwarded-for"] = fwd;
  const idem = req.headers.get("idempotency-key");
  if (idem) h["idempotency-key"] = idem.slice(0, 80);
  return h;
}

/** `down` holds the API's answer when it could not be asked (asleep, restarting): the sign-in may still be fine. */
export type Refreshed = { tokens: Tokens | null; down?: { status: number; body: string } };

// A refresh token works once, and using it twice signs the student out (it looks like a stolen token). A page that loads
// several things at the same moment sends the same token several times, so those requests share one refresh.
const KEEP_MS = 30_000;
const running = new Map<string, Promise<Refreshed>>();

export function refreshTokens(refresh: string, req: NextRequest): Promise<Refreshed> {
  let p = running.get(refresh);
  if (!p) {
    p = askRefresh(refresh, req);
    running.set(refresh, p);
    const forget = () => { running.delete(refresh); };
    p.then((r) => { if (r.down) forget(); else setTimeout(forget, KEEP_MS).unref(); }, forget);
  }
  return p;
}

async function askRefresh(refresh: string, req: NextRequest): Promise<Refreshed> {
  const r = await backendFetch(`${BACKEND_URL}/auth/refresh`, {
    method: "POST",
    headers: { "content-type": "application/json", ...clientHeaders(req) },
    body: JSON.stringify({ refresh_token: refresh }),
    cache: "no-store",
  });
  if (r.ok) return { tokens: (await r.json()) as Tokens };
  if (r.status >= 500 || r.status === 429) return { tokens: null, down: { status: r.status, body: await r.text() } };
  return { tokens: null };
}
