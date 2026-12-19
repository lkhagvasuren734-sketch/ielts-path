"use client";

import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { Suspense, useState } from "react";
import { ErrorNote } from "@/components/ui";
import { PasswordChecklist, passwordRules } from "@/components/PasswordChecklist";
import { PasswordInput } from "@/components/PasswordInput";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

function ResetForm() {
  const { t, lang } = useI18n();
  const mn = lang === "mn";
  const token = useSearchParams().get("token") ?? "";
  const [password, setPassword] = useState("");
  const [again, setAgain] = useState("");
  const rules = passwordRules(password);
  const ok = rules.length && rules.letter && rules.digit && password === again;
  const [done, setDone] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      await api.post("/auth/reset-password", { token, password });
      setDone(true);
    } catch (err) {
      if (err instanceof ApiError && err.code === "validation_error") setError(t("auth.passwordHint"));
      else setError(err instanceof ApiError ? (mn && err.messageMn) || err.message : t("common.error"));
    } finally {
      setBusy(false);
    }
  }

  return (
    <div>
      <h1 className="text-3xl font-bold tracking-tight text-navy-900">{mn ? "Шинэ нууц үг" : "Set a new password"}</h1>
      {done ? (
        <div className="mt-6 space-y-4">
          <p role="status" className="rounded-xl bg-sage-50 px-4 py-3 text-sm text-sage-700">{mn ? "Нууц үг шинэчлэгдлээ. Бүх төхөөрөмжөөс гарсан тул шинэ нууц үгээрээ нэвтэрнэ үү." : "Password updated. You were signed out everywhere; sign in with the new password."}</p>
          <Link href="/login" className="btn-primary inline-block px-6 py-3">{t("auth.login")}</Link>
        </div>
      ) : !token ? (
        <div className="mt-6"><ErrorNote message={mn ? "Холбоос буруу байна." : "This link is not valid."} /><p className="mt-4 text-sm"><Link href="/forgot-password" className="font-semibold text-sage-700 hover:underline">{mn ? "Шинэ холбоос авах" : "Get a new link"}</Link></p></div>
      ) : (
        <form onSubmit={submit} className="mt-6 space-y-4">
          {error && <ErrorNote message={error} />}
          <div>
            <label className="label" htmlFor="password">{t("auth.password")}</label>
            <PasswordInput id="password" required minLength={8} autoComplete="new-password" value={password} onChange={(e) => setPassword(e.target.value)} />
            <PasswordChecklist password={password} />
          </div>
          <div>
            <label className="label" htmlFor="password2">{mn ? "Нууц үгээ давтах" : "Repeat password"}</label>
            <PasswordInput id="password2" required autoComplete="new-password" value={again} onChange={(e) => setAgain(e.target.value)} />
            {again.length > 0 && password !== again && <p role="alert" className="mt-1 text-xs text-red-700">{mn ? "Нууц үг таарахгүй байна." : "Passwords do not match."}</p>}
          </div>
          <button className="btn-primary w-full py-3" disabled={busy || !ok}>{busy ? t("common.loading") : mn ? "Нууц үг хадгалах" : "Save password"}</button>
          {error && <p className="text-sm"><Link href="/forgot-password" className="font-semibold text-sage-700 hover:underline">{mn ? "Шинэ холбоос авах" : "Get a new link"}</Link></p>}
        </form>
      )}
    </div>
  );
}

export default function ResetPasswordPage() {
  return <Suspense><ResetForm /></Suspense>;
}
