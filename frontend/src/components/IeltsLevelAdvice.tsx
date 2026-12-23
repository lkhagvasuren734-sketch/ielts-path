"use client";

import Link from "next/link";
import { useI18n } from "@/lib/i18n";
import { useMe } from "@/lib/me";

/** IELTS has no level lock. Students who have not finished B1 get this advice instead. */
export function IeltsLevelAdvice() {
  const { lang } = useI18n();
  const { me } = useMe();
  const level = me?.profile?.current_level ?? me?.profile?.self_reported_level ?? "A1";
  if (!me || me.user.role === "admin" || ["B2", "C1", "C2"].includes(level)) return null;
  const mn = lang === "mn";
  return (
    <div role="note" className="rounded-xl border border-amber-200 bg-amber-50 px-4 py-3 text-sm text-amber-900">
      {mn ? "Эхлээд B1 түвшнээ дуусгахыг зөвлөж байна. Гэхдээ та IELTS-ийг одоо ч эхэлж болно. " : "We recommend finishing B1 first, but you can start IELTS now. "}
      <Link href="/learning" className="font-semibold underline">{mn ? "Хичээл рүү" : "Go to lessons"}</Link>
    </div>
  );
}
