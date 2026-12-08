"use client";

export class ApiError extends Error {
  constructor(public status: number, public code: string, message: string, public messageMn?: string | null,
              public details?: unknown) {
    super(message);
  }
}

async function parse<T>(r: Response): Promise<T> {
  const data = await r.json().catch(() => ({}));
  if (!r.ok) {
    const e = (data as { error?: { code?: string; message?: string; message_mn?: string; details?: unknown } }).error ?? {};
    throw new ApiError(r.status, e.code ?? "error", e.message ?? `Request failed (${r.status})`,
      e.message_mn ?? `Алдаа гарлаа (${r.status}). Дахин оролдоно уу.`, e.details);
  }
  return data as T;
}

const mutateHeaders = { "content-type": "application/json", "x-ielts-csrf": "1" };

export const api = {
  get: <T>(path: string) => fetch(`/api/backend${path}`, { cache: "no-store" }).then((r) => parse<T>(r)),
  post: <T>(path: string, body?: unknown, headers?: Record<string, string>) =>
    fetch(`/api/backend${path}`, { method: "POST", headers: { ...mutateHeaders, ...headers }, body: JSON.stringify(body ?? {}) }).then((r) => parse<T>(r)),
  put: <T>(path: string, body?: unknown) =>
    fetch(`/api/backend${path}`, { method: "PUT", headers: mutateHeaders, body: JSON.stringify(body ?? {}) }).then((r) => parse<T>(r)),
  patch: <T>(path: string, body?: unknown) =>
    fetch(`/api/backend${path}`, { method: "PATCH", headers: mutateHeaders, body: JSON.stringify(body ?? {}) }).then((r) => parse<T>(r)),
  del: <T>(path: string) => fetch(`/api/backend${path}`, { method: "DELETE", headers: mutateHeaders }).then((r) => parse<T>(r)),
  upload: <T>(path: string, form: FormData) =>
    fetch(`/api/backend${path}`, { method: "POST", headers: { "x-ielts-csrf": "1" }, body: form }).then((r) => parse<T>(r)),
  auth: (action: "login" | "register" | "google" | "logout", body?: unknown) =>
    fetch(`/api/auth/${action}`, { method: "POST", headers: mutateHeaders, body: JSON.stringify(body ?? {}) }).then((r) => parse<{ ok: true }>(r)),
};
