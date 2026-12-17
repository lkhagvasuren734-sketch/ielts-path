"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import { Icon } from "@/components/icons";
import { LanguageToggle, Logo } from "@/components/ui";
import { useI18n } from "@/lib/i18n";

type Plan = { code: string; name_en: string; name_mn: string; price_mnt: number; months?: number };

export default function Landing() {
  const { lang } = useI18n();
  const [plans, setPlans] = useState<Plan[]>([]);
  useEffect(() => { api.get<Plan[]>("/billing/plans").then(setPlans).catch(() => {}); }, []);
  const mn = lang === "mn";
  const features = [
    { icon: "learning", en: ["Adaptive learning path", "Your path is built from your placement results and updated as you learn — more practice where you are weakest."],
      mn: ["Хувийн суралцах зам", "Түвшин тогтоох шалгалтын үр дүнгээр зам тань гарч, суралцах явцад шинэчлэгдэнэ — сул талдаа илүү дасгал."] },
    { icon: "grammar", en: ["Real foundations", "Structured General English from A1 to C2: grammar, vocabulary, writing, listening and speaking."],
      mn: ["Бат бөх суурь", "A1-ээс C2 хүртэл системтэй ерөнхий англи хэл: дүрэм, үгсийн сан, бичих, сонсох, ярих."] },
    { icon: "ielts", en: ["IELTS Academic preparation", "All four skills with IELTS question types and estimated band feedback (not an official score)."],
      mn: ["IELTS Академик бэлтгэл", "Дөрвөн чадвар, IELTS-ийн асуултын төрлүүд, ойролцоо онооны үнэлгээ (албан ёсны оноо биш)."] },
    { icon: "speaking", en: ["Explanations in Mongolian", "Learn in English, with clear Mongolian explanations whenever you need them."],
      mn: ["Монгол тайлбартай", "Англиар суралцаж, хэрэгтэй үедээ Монгол хэлээр тодорхой тайлбар авна."] },
  ];
  const steps = mn
    ? ["Дүрмийн тайлбар", "Дүрмийн дасгал", "Бичих", "Сонсох", "Ярих", "Давтлага ба шалгалт"]
    : ["Grammar explanation", "Grammar exercises", "Writing", "Listening", "Speaking", "Revision & check"];

  return (
    <div className="bg-white">
      <header className="mx-auto flex max-w-6xl items-center justify-between px-5 py-5">
        <Logo />
        <div className="flex items-center gap-2 sm:gap-3">
          <LanguageToggle compact />
          <Link href="/login" className="btn-ghost hidden sm:inline-flex">{mn ? "Нэвтрэх" : "Sign in"}</Link>
          <Link href="/register" className="btn-primary">{mn ? "Үнэгүй эхлэх" : "Start free"}</Link>
        </div>
      </header>

      <section className="mx-auto grid max-w-6xl items-center gap-10 px-5 pb-16 pt-8 lg:grid-cols-2 lg:pt-16">
        <div>
          <span className="chip bg-sage-100 text-sage-700">{mn ? "24 цагийн үнэгүй туршилт" : "24-hour free trial"}</span>
          <h1 className="mt-4 text-4xl font-bold leading-tight tracking-tight text-navy-900 sm:text-5xl">
            {mn ? "Эхлээд жинхэнэ англи хэлээ, дараа нь IELTS." : "Real English first. Then IELTS."}
          </h1>
          <p className="mt-5 max-w-xl text-lg text-slate-600">
            {mn
              ? "Зөвхөн жишиг шалгалт давтаад өндөр оноо авахгүй. IELTS Path таны суурь чадварыг хөгжүүлж, хувийн замаар IELTS-д бэлтгэнэ."
              : "Mock tests alone won't get you a high score. IELTS Path builds your fundamental skills and prepares you for IELTS on a personal path."}
          </p>
          <div className="mt-8 flex flex-wrap gap-3">
            <Link href="/register" className="btn-accent px-6 py-3 text-base">{mn ? "Үнэгүй бүртгүүлэх" : "Create free account"}</Link>
            <Link href="/login" className="btn-outline px-6 py-3 text-base">{mn ? "Нэвтрэх" : "Sign in"}</Link>
          </div>
        </div>
        <div className="card relative overflow-hidden bg-navy-900 p-6 text-white">
          <p className="text-xs font-semibold uppercase tracking-wider text-sage-300">{mn ? "Жишээ үнэлгээний тайлан" : "Sample assessment report"}</p>
          {[["Grammar", 65], ["Writing", 42], ["Listening", 78]].map(([k, v]) => (
            <div key={k} className="mt-4">
              <div className="mb-1 flex justify-between text-sm"><span>{k}</span><span>{v}%</span></div>
              <div className="h-2 rounded-full bg-navy-700"><div className={`h-2 rounded-full ${k === "Writing" ? "bg-amber-400" : "bg-sage-400"}`} style={{ width: `${v}%` }} /></div>
            </div>
          ))}
          <div className="mt-6 rounded-xl bg-navy-800 p-4 text-sm">
            <p className="font-semibold">{mn ? "Тооцоолсон түвшин: B1" : "Estimated level: B1"}</p>
            <p className="text-navy-200">{mn ? "Анхаарах чадвар: Бичих → илүү олон бичих хичээл таны замд нэмэгдлээ." : "Focus skill: Writing → more writing lessons added to your path."}</p>
          </div>
        </div>
      </section>

      <section className="bg-slate-50 py-16">
        <div className="mx-auto grid max-w-6xl gap-5 px-5 sm:grid-cols-2 lg:grid-cols-4">
          {features.map((f) => {
            const [title, body] = mn ? f.mn : f.en;
            return (
              <div key={f.icon} className="card p-6">
                <span className="flex h-11 w-11 items-center justify-center rounded-2xl bg-navy-50 text-navy-700"><Icon name={f.icon} /></span>
                <h3 className="mt-4 font-semibold text-navy-900">{title}</h3>
                <p className="mt-1.5 text-sm text-slate-600">{body}</p>
              </div>
            );
          })}
        </div>
      </section>

      <section className="mx-auto max-w-6xl px-5 py-16">
        <h2 className="text-2xl font-bold text-navy-900">{mn ? "Модуль бүр 6 алхамтай" : "Every module, six steps"}</h2>
        <ol className="mt-6 grid gap-3 sm:grid-cols-3 lg:grid-cols-6">
          {steps.map((s, i) => (
            <li key={s} className="card p-4"><span className="text-sm font-bold text-sage-600">{i + 1}</span><p className="mt-1 text-sm font-semibold text-navy-900">{s}</p></li>
          ))}
        </ol>
      </section>

      <section className="mx-auto max-w-6xl px-5 pb-20">
        <div className="card bg-navy-900 p-8 text-white">
          <div className="flex flex-col items-start justify-between gap-4 sm:flex-row sm:items-center">
            <div>
              <p className="text-sm text-navy-200">IELTS PATH {mn ? "гишүүнчлэл" : "membership"}</p>
              <p className="mt-1 text-sm text-navy-200">{mn ? "Түвшин бүрийн 1-р хичээл үнэгүй · Автомат төлбөргүй · 6 сараар төлбөл 20% хөнгөлөлт" : "The first lesson of every level is free · No automatic charges · 20% off when you pay for 6 months"}</p>
            </div>
            <Link href="/register" className="btn bg-sage-500 px-6 py-3 text-white hover:bg-sage-400">{mn ? "Үнэгүй туршиж үзэх" : "Try it free"}</Link>
          </div>
          {plans.filter((p) => !p.months || p.months === 1).length > 0 && (
            <ul className="mt-6 grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
              {plans.filter((p) => !p.months || p.months === 1).map((p) => (
                <li key={p.code} className="rounded-xl bg-white/10 px-4 py-3">
                  <p className="text-sm text-navy-100">{mn ? p.name_mn : p.name_en}</p>
                  <p className="mt-1 text-xl font-bold">{p.price_mnt.toLocaleString("en-US")} ₮ <span className="text-xs font-medium text-navy-200">/ {mn ? "1 сар" : "1 month"}</span></p>
                </li>
              ))}
            </ul>
          )}
        </div>
        <p className="mt-6 text-center text-xs text-slate-400">
          {mn ? "IELTS Path нь IELTS-ийн албан ёсны байгууллага биш. AI-ийн онооны тооцоо албан ёсны IELTS оноо биш." : "IELTS Path is not affiliated with the official IELTS partners. AI band estimates are not official IELTS scores."}
        </p>
      </section>
    </div>
  );
}
