"use client";

import Link from "next/link";
import { useState } from "react";
import { ErrorNote } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

export default function ForgotPasswordPage() {
  const { t, lang } = useI18n();
  const mn = lang === "mn";
  const [email, setEmail] = useState("");
  const [done, setDone] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      await api.post("/auth/forgot-password", { email });
      setDone(true);
    } catch (err) {
      setError(err instanceof ApiError ? (mn && err.messageMn) || err.message : t("common.error"));
    } finally {
      setBusy(false);
    }
  }

  return (
    <div>
      <h1 className="text-3xl font-bold tracking-tight text-navy-900">{mn ? "Нууц үг сэргээх" : "Reset your password"}</h1>
      {done ? (
        <p role="status" className="mt-6 rounded-xl bg-sage-50 px-4 py-3 text-sm text-sage-700">
          {mn ? "Хэрэв энэ имэйл бүртгэлтэй бол нууц үг сэргээх холбоос илгээгдлээ. Имэйлээ (spam хавтсыг оролцуулан) шалгана уу. Холбоос 1 цагийн дотор хүчинтэй."
            : "If this email has an account, we sent a reset link. Check your inbox (and spam). The link is valid for 1 hour."}
        </p>
      ) : (
        <form onSubmit={submit} className="mt-6 space-y-4">
          <p className="text-sm text-slate-600">{mn ? "Бүртгэлтэй имэйлээ оруулна уу. Бид шинэ нууц үг тохируулах холбоос илгээнэ." : "Enter your account email and we will send you a link to set a new password."}</p>
          {error && <ErrorNote message={error} />}
          <div>
            <label className="label" htmlFor="email">{t("auth.email")}</label>
            <input id="email" type="email" required autoComplete="email" className="input" value={email} onChange={(e) => setEmail(e.target.value)} />
          </div>
          <button className="btn-primary w-full py-3" disabled={busy}>{busy ? t("common.loading") : mn ? "Холбоос илгээх" : "Send reset link"}</button>
        </form>
      )}
      <p className="mt-6 text-sm"><Link href="/login" className="font-semibold text-sage-700 hover:underline">{t("auth.login")}</Link></p>
    </div>
  );
}
