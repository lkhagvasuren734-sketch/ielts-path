"use client";

import Link from "next/link";
import type { ReactNode } from "react";
import { LanguageToggle, Logo } from "./ui";
import { useI18n } from "@/lib/i18n";

/** Sign-in / sign-up pages: one centred rounded card with the logo on top, in the app's normal colours. */
export function AuthFrame({ children }: { children: ReactNode }) {
  const { lang } = useI18n();
  return (
    <div className="flex min-h-dvh flex-col px-4 py-5 sm:px-8">
      <div className="flex justify-end"><LanguageToggle /></div>
      <div className="mx-auto flex w-full max-w-md flex-1 flex-col justify-center py-8">
        <div className="card rounded-3xl p-6 shadow-lg sm:p-8">
          <div className="mb-6 flex justify-center"><Logo /></div>
          {children}
        </div>
        <p className="mt-6 text-center text-sm text-slate-500">
          {lang === "mn" ? "Эхлээд англи хэлний суурь чадвараа хөгжүүл." : "Build your fundamental English first."}
        </p>
      </div>
      <p className="flex justify-center gap-4 text-xs text-slate-500">
        <Link href="/terms" className="hover:underline">{lang === "mn" ? "Үйлчилгээний нөхцөл" : "Terms"}</Link>
        <Link href="/privacy" className="hover:underline">{lang === "mn" ? "Нууцлал" : "Privacy"}</Link>
      </p>
    </div>
  );
}
