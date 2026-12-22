"use client";

import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { Suspense, useCallback, useState } from "react";
import { PasswordInput } from "@/components/PasswordInput";
import { GoogleButton } from "@/components/GoogleButton";
import { ErrorNote } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

/** Only pages of this site: "//host" and "/\\host" would send the student to another website after signing in. */
const safeNext = (next: string | null) => (next && /^\/(?![/\\])[^\\\s]*$/.test(next) ? next : "/dashboard");

function LoginForm() {
  const { t, lang } = useI18n();
  const router = useRouter();
  const params = useSearchParams();
  const next = params.get("next");
  const replaced = params.get("reason") === "session";
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const go = useCallback(() => router.replace(safeNext(next)), [router, next]);

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      await api.auth("login", { email, password });
      go();
    } catch (err) {
      setError(err instanceof ApiError ? (lang === "mn" && err.messageMn) || err.message : t("common.error"));
    } finally {
      setBusy(false);
    }
  }

  return (
    <div>
      <h1 className="text-3xl font-bold tracking-tight text-navy-900">{t("auth.login")}</h1>
      <form onSubmit={submit} className="mt-8 space-y-4">
        {replaced && !error && <p role="status" className="rounded-xl bg-amber-50 px-4 py-3 text-sm text-amber-900">{lang === "mn" ? "Холболт хаагдсан байна. Нэг хаягаар зэрэг зөвхөн нэг төхөөрөмж дээр нэвтэрч болно. Дахин нэвтэрнэ үү." : "Your session ended. An account can be signed in on one device at a time. Please sign in again."}</p>}
        {error && <ErrorNote message={error} />}
        <div>
          <label className="label" htmlFor="email">{t("auth.email")}</label>
          <input id="email" type="email" autoComplete="email" required className="input" value={email} onChange={(e) => setEmail(e.target.value)} />
        </div>
        <div>
          <label className="label" htmlFor="password">{t("auth.password")}</label>
          <PasswordInput id="password" autoComplete="current-password" required value={password}
            onChange={(e) => setPassword(e.target.value)} />
        </div>
        <div className="text-right text-sm"><Link href="/forgot-password" className="font-semibold text-sage-700 hover:underline">{lang === "mn" ? "Нууц үгээ мартсан уу?" : "Forgot password?"}</Link></div>
        <button className="btn-primary w-full py-3" disabled={busy}>{busy ? t("common.loading") : t("auth.login")}</button>
      </form>
      {process.env.NEXT_PUBLIC_GOOGLE_CLIENT_ID && (
        <>
          <div className="my-6 flex items-center gap-3 text-xs font-semibold uppercase tracking-wide text-slate-400"><span className="h-px flex-1 bg-slate-200" />{t("auth.or")}<span className="h-px flex-1 bg-slate-200" /></div>
          <GoogleButton onDone={go} onError={setError} />
        </>
      )}
      <p className="mt-6 text-center text-sm text-slate-600">
        {t("auth.noAccount")} <Link href="/register" className="font-semibold text-sage-700 hover:underline">{t("auth.register")}</Link>
      </p>
    </div>
  );
}

export default function LoginPage() {
  return <Suspense><LoginForm /></Suspense>;
}
