"use client";

import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { Suspense, useCallback, useState } from "react";
import { PasswordChecklist, passwordRules } from "@/components/PasswordChecklist";
import { PasswordInput } from "@/components/PasswordInput";
import { GoogleButton } from "@/components/GoogleButton";
import { ErrorNote } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";
import { withNext } from "@/lib/next";

function RegisterForm() {
  const { t, lang } = useI18n();
  const router = useRouter();
  const next = useSearchParams().get("next");
  const [form, setForm] = useState({ full_name: "", email: "", password: "" });
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [agree, setAgree] = useState(false);
  const [again, setAgain] = useState("");
  const rules = passwordRules(form.password);
  const strongOk = rules.length && rules.letter && rules.digit;
  const matches = form.password === again;
  const go = useCallback(() => router.replace(withNext("/onboarding", next)), [router, next]);

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    if (!matches) {
      setError(lang === "mn" ? "Нууц үг хоёр талбарт таарахгүй байна." : "The two passwords do not match.");
      return;
    }
    setBusy(true);
    setError(null);
    try {
      await api.auth("register", { ...form, preferred_language: lang });
      go();
    } catch (err) {
      if (err instanceof ApiError && err.code === "validation_error") {
        setError(lang === "mn" ? "Мэдээллээ шалгана уу. " + t("auth.passwordHint") : "Please check your details. " + t("auth.passwordHint"));
      } else {
        setError(err instanceof ApiError ? (lang === "mn" && err.messageMn) || err.message : t("common.error"));
      }
    } finally {
      setBusy(false);
    }
  }

  const set = (k: keyof typeof form) => (e: React.ChangeEvent<HTMLInputElement>) => setForm({ ...form, [k]: e.target.value });
  return (
    <div>
      <h1 className="text-3xl font-bold tracking-tight text-navy-900">{t("auth.register")}</h1>
      <div className="mt-5 rounded-xl bg-sage-50 px-4 py-3 text-sm text-sage-700">{t("auth.trialNote")}</div>
      <form onSubmit={submit} className="mt-6 space-y-4">
        {error && <ErrorNote message={error} />}
        <div>
          <label className="label" htmlFor="name">{t("auth.name")}</label>
          <input id="name" required maxLength={120} autoComplete="name" className="input" value={form.full_name} onChange={set("full_name")} />
        </div>
        <div>
          <label className="label" htmlFor="email">{t("auth.email")}</label>
          <input id="email" type="email" required autoComplete="email" className="input" value={form.email} onChange={set("email")} />
        </div>
        <div>
          <label className="label" htmlFor="password">{t("auth.password")}</label>
          <PasswordInput id="password" required minLength={8} autoComplete="new-password" value={form.password} onChange={set("password")} />
          <PasswordChecklist password={form.password} />
        </div>
        <div>
          <label className="label" htmlFor="password2">{lang === "mn" ? "Нууц үгээ давтах" : "Repeat password"}</label>
          <PasswordInput id="password2" required autoComplete="new-password" value={again} onChange={(e) => setAgain(e.target.value)} />
          {again.length > 0 && !matches && <p role="alert" className="mt-1 text-xs text-red-700">{lang === "mn" ? "Нууц үг таарахгүй байна." : "Passwords do not match."}</p>}
          {again.length > 0 && matches && strongOk && <p className="mt-1 text-xs text-sage-700">{lang === "mn" ? "Нууц үг таарч байна." : "Passwords match."}</p>}
        </div>
        <label className="flex items-start gap-2 text-sm text-slate-600">
          <input type="checkbox" required checked={agree} onChange={(e) => setAgree(e.target.checked)} className="mt-1" />
          <span>{lang === "mn" ? <>Би <Link href="/terms" target="_blank" className="font-semibold text-sage-700 hover:underline">үйлчилгээний нөхцөл</Link> болон <Link href="/privacy" target="_blank" className="font-semibold text-sage-700 hover:underline">нууцлалын бодлого</Link>-той танилцаж, зөвшөөрч байна.</>
            : <>I have read and agree to the <Link href="/terms" target="_blank" className="font-semibold text-sage-700 hover:underline">Terms of Service</Link> and <Link href="/privacy" target="_blank" className="font-semibold text-sage-700 hover:underline">Privacy Policy</Link>.</>}</span>
        </label>
        <button className="btn-accent w-full py-3" disabled={busy || !agree || !strongOk || !matches}>{busy ? t("common.loading") : t("auth.register")}</button>
      </form>
      {process.env.NEXT_PUBLIC_GOOGLE_CLIENT_ID && (
        <>
          <div className="my-6 flex items-center gap-3 text-xs font-semibold uppercase tracking-wide text-slate-400"><span className="h-px flex-1 bg-slate-200" />{t("auth.or")}<span className="h-px flex-1 bg-slate-200" /></div>
          <GoogleButton onDone={go} onError={setError} />
        </>
      )}
      <p className="mt-6 text-center text-sm text-slate-600">
        {t("auth.haveAccount")} <Link href={withNext("/login", next)} className="font-semibold text-sage-700 hover:underline">{t("auth.login")}</Link>
      </p>
    </div>
  );
}

export default function RegisterPage() {
  return <Suspense><RegisterForm /></Suspense>;
}
