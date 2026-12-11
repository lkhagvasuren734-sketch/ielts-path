"use client";

import Link from "next/link";
import type { ReactNode } from "react";
import { LanguageToggle, Logo } from "./ui";
import { useI18n } from "@/lib/i18n";

export function AuthFrame({ children }: { children: ReactNode }) {
  const { lang } = useI18n();
  return (
    <div className="grid min-h-dvh lg:grid-cols-2">
      <div className="flex flex-col px-5 py-6 sm:px-10">
        <div className="flex items-center justify-between">
          <Logo />
          <LanguageToggle />
        </div>
        <div className="mx-auto flex w-full max-w-md flex-1 flex-col justify-center py-10">{children}</div>
        <p className="flex gap-4 text-xs text-slate-500">
          <Link href="/terms" className="hover:underline">{lang === "mn" ? "Үйлчилгээний нөхцөл" : "Terms"}</Link>
          <Link href="/privacy" className="hover:underline">{lang === "mn" ? "Нууцлал" : "Privacy"}</Link>
        </p>
      </div>
      <div className="relative hidden overflow-hidden bg-navy-900 lg:block">
        <div className="absolute -right-24 -top-24 h-96 w-96 rounded-full bg-sage-500/20 blur-3xl" />
        <div className="absolute -bottom-32 left-10 h-96 w-96 rounded-full bg-navy-500/30 blur-3xl" />
        <div className="relative flex h-full flex-col justify-end p-14 text-white">
          <p className="text-3xl font-semibold leading-snug">
            {lang === "mn"
              ? "“Зөвхөн жишиг шалгалт давтаад өндөр оноо авахгүй. Эхлээд англи хэлний суурь чадвараа хөгжүүл.”"
              : "“You can’t reach a high IELTS score with mock tests alone. Build your fundamental English first.”"}
          </p>
          <p className="mt-4 text-navy-200">IELTS Path</p>
        </div>
      </div>
    </div>
  );
}
