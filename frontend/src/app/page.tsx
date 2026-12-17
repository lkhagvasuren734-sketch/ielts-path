"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import { LanguageToggle, Logo } from "@/components/ui";
import { useI18n } from "@/lib/i18n";

type Plan = { code: string; name_en: string; name_mn: string; price_mnt: number; months?: number };

const LEVELS = ["A1", "A2", "B1", "B2", "C1", "C2"];

export default function Landing() {
  const { lang } = useI18n();
  const mn = lang === "mn";
  const t = (en: string, m: string) => (mn ? m : en);
  const [plans, setPlans] = useState<Plan[]>([]);
  useEffect(() => { api.get<Plan[]>("/billing/plans").then(setPlans).catch(() => {}); }, []);
  const monthly = plans.filter((p) => !p.months || p.months === 1);

  const strip = [
    t("A1–C2 foundations", "A1–C2 суурь"), t("Adaptive practice", "Хувийн дасгал"),
    t("Mongolian support", "Монгол тайлбар"), t("IELTS Academic practice", "IELTS Академик бэлтгэл"),
  ];
  const courses = [
    { img: "/practical/v2/airport-1.webp", tag: "A1–B2", en: ["Practical English", "Build confidence in real-life situations: travelling, shopping, work and everyday conversation.", "Everyday English"],
      mn: ["Хэрэглээний англи хэл", "Аялал, дэлгүүр, ажил, өдөр тутмын яриа зэрэг бодит нөхцөлд өөртөө итгэлтэй ярьж сурна.", "Өдөр тутмын англи"], href: "/practical" },
    { img: "/practical/v2/school-1.webp", tag: "A1–C2", en: ["General English", "Develop grammar, vocabulary, writing, listening and speaking with structured daily lessons.", "Core English skills"],
      mn: ["Ерөнхий англи хэл", "Дүрэм, үгсийн сан, бичих, сонсох, ярих чадвараа өдөр бүрийн системтэй хичээлээр хөгжүүлнэ.", "Үндсэн чадвар"], href: "/learning" },
    { img: "/practical/v2/office-3.webp", tag: "B1–C2", en: ["IELTS Preparation", "Prepare for Academic IELTS with question types, skill-building exercises and estimated feedback.", "Exam skills"],
      mn: ["IELTS бэлтгэл", "Асуултын төрөл, чадвар хөгжүүлэх дасгал, ойролцоо онооны үнэлгээгээр Академик IELTS-д бэлтгэнэ.", "Шалгалтын чадвар"], href: "/ielts-tests" },
  ];
  const steps = [
    [t("Start at the right level", "Зөв түвшнээс эхэл"), t("Choose a starting level, or take the free level test: grammar, writing, listening and speaking.", "Түвшнээ сонго, эсвэл үнэгүй түвшин тогтоох шалгалт (дүрэм, бичих, сонсох, ярих) өг.")],
    [t("Follow a personalised plan", "Хувийн төлөвлөгөөгөө дага"), t("Build a stronger general English foundation and focus on the skills you need most.", "Ерөнхий англи хэлний суурь чадвараа бэхжүүлж, хамгийн их хэрэгтэй чадвар дээрээ төвлөр.")],
    [t("Prepare for IELTS with confidence", "IELTS-д итгэлтэй бэлтгэ"), t("Pass the B1 exam to open IELTS lessons, learn the question types and review your progress.", "B1 шалгалтаа давж IELTS хичээлээ нээж, асуултын төрлүүдийг сурч, ахицаа хянаарай.")],
  ];
  const module = [
    t("Grammar explanation", "Дүрмийн тайлбар"), t("Grammar practice", "Дүрмийн дасгал"), t("Writing", "Бичих"),
    t("Listening", "Сонсох"), t("Speaking", "Ярих"), t("Review & quiz", "Давтлага ба шалгалт"),
  ];
  const faq = [
    [t("Is IELTS Path suitable for beginners?", "Эхлэн суралцагчдад тохирох уу?"), t("Yes. A1–A2 lessons are open to every member and start from the basics, with Mongolian explanations.", "Тийм. A1–A2 хичээлүүд бүх гишүүнд нээлттэй, суурь мэдлэгээс эхэлж Монгол тайлбартай.")],
    [t("What is free?", "Юу үнэгүй вэ?"), t("The first lesson of every level, two Practical English topics (mall and airport) and the level test are free with a registered account.", "Түвшин бүрийн 1-р хичээл, Хэрэглээний англи хэлний хоёр сэдэв (худалдааны төв, онгоцны буудал), түвшин тогтоох шалгалт бүртгэлтэй хэрэглэгчид үнэгүй.")],
    [t("Will the platform give me an official IELTS score?", "Албан ёсны IELTS оноо өгөх үү?"), t("No. Estimated results help you practise, but only an official IELTS test gives an official score.", "Үгүй. Ойролцоо үнэлгээ нь дадлагад тусална, албан ёсны оноог зөвхөн IELTS шалгалт өгнө.")],
    [t("Is there automatic payment?", "Автомат төлбөр суутгах уу?"), t("No. Every payment is a new, explicit choice by you.", "Үгүй. Төлбөр бүрийг та өөрөө шинээр, ухамсартайгаар хийнэ.")],
  ];

  return (
    <div className="bg-white text-navy-900">
      <header className="sticky top-0 z-20 border-b border-slate-200 bg-white/95 backdrop-blur">
        <div className="mx-auto flex max-w-6xl items-center justify-between gap-4 px-5 py-3">
          <Logo />
          <nav className="hidden items-center gap-7 text-sm font-medium text-slate-600 md:flex">
            <a href="#courses" className="hover:text-sky-600">{t("Courses", "Хичээлүүд")}</a>
            <a href="#journey" className="hover:text-sky-600">{t("How it works", "Хэрхэн ажилладаг")}</a>
            <a href="#pricing" className="hover:text-sky-600">{t("Pricing", "Үнэ")}</a>
          </nav>
          <div className="flex items-center gap-2 sm:gap-3">
            <LanguageToggle compact />
            <Link href="/login" className="hidden px-2 text-sm font-semibold hover:text-sky-600 sm:inline-block">{t("Log in", "Нэвтрэх")}</Link>
            <Link href="/register" className="btn-primary">{t("Get started", "Эхлэх")}</Link>
          </div>
        </div>
      </header>

      <section className="mx-auto grid max-w-6xl items-center gap-12 px-5 pb-16 pt-12 lg:grid-cols-[.92fr_1.08fr] lg:pt-16">
        <div>
          <p className="text-xs font-bold uppercase tracking-wide text-sky-600">{t("English learning & IELTS preparation", "Англи хэл сурах ба IELTS бэлтгэл")}</p>
          <h1 className="mt-4 text-4xl font-extrabold leading-[1.08] tracking-tight sm:text-5xl lg:text-6xl">
            {mn ? "Эхлээд жинхэнэ англи хэл." : "Real English first."}
            <span className="block text-sky-600">{mn ? "Дараа нь IELTS." : "IELTS next."}</span>
          </h1>
          <p className="mt-6 max-w-xl text-lg leading-relaxed text-slate-600">
            {t("Build a strong English foundation with a learning plan that adapts to your level and prepares you for IELTS when you're ready.",
              "Таны түвшинд зохицдог суралцах төлөвлөгөөгөөр англи хэлний бат суурь тавьж, бэлэн болмогц IELTS-д бэлтгэнэ.")}
          </p>
          <div className="mt-8 flex flex-wrap gap-3">
            <Link href="/register" className="btn-primary px-6 py-3 text-base">{t("Find my learning path", "Суралцах замаа олох")}</Link>
            <a href="#courses" className="btn-outline px-6 py-3 text-base">{t("Explore courses", "Хичээлүүдийг үзэх")}</a>
          </div>
          <p className="mt-4 flex flex-wrap items-center gap-2 text-sm font-medium text-slate-500">
            <span className="text-sage-600">✓</span>{t("First lesson of every level is free", "Түвшин бүрийн 1-р хичээл үнэгүй")}
            <span className="mx-1 text-slate-300">•</span>{t("No automatic payment", "Автомат төлбөргүй")}
          </p>
        </div>

        <div className="card p-6 shadow-lg" aria-label={t("Sample learning dashboard", "Жишээ суралцах самбар")}>
          <div className="flex items-start justify-between gap-3">
            <div>
              <p className="text-xs font-medium text-slate-500">{t("Sample learning plan", "Жишээ суралцах төлөвлөгөө")}</p>
              <h2 className="text-xl font-bold">{t("Your English progress", "Таны англи хэлний ахиц")}</h2>
            </div>
            <span className="chip bg-sky-50 text-sky-700">B1 {t("Intermediate", "Дунд шат")}</span>
          </div>
          <ol className="relative mt-6 grid grid-cols-6 text-center text-xs font-semibold">
            <div className="absolute left-[8%] right-[8%] top-3 h-0.5 bg-slate-200" />
            <div className="absolute left-[8%] top-3 h-0.5 w-[34%] bg-navy-800" />
            {LEVELS.map((l, i) => (
              <li key={l} className="relative">
                <span className={`mx-auto flex h-6 w-6 items-center justify-center rounded-full border-2 bg-white text-[11px] ${i < 2 ? "border-navy-800 bg-navy-800 text-white" : i === 2 ? "border-navy-800 text-navy-800 ring-4 ring-navy-100" : "border-slate-300 text-slate-300"}`}>{i < 2 ? "✓" : ""}</span>
                <span className={`mt-1.5 block ${i <= 2 ? "text-navy-900" : "text-slate-400"}`}>{l}</span>
              </li>
            ))}
          </ol>
          <div className="mt-6 grid gap-4 sm:grid-cols-[1.1fr_.9fr]">
            <div className="rounded-xl border border-slate-200 p-4">
              <h3 className="text-sm font-bold">{t("Skills assessment", "Чадварын үнэлгээ")}</h3>
              {[[t("Grammar", "Дүрэм"), 65, false], [t("Writing", "Бичих"), 42, true], [t("Listening", "Сонсох"), 78, false]].map(([k, v, weak]) => (
                <div key={String(k)} className="mt-3">
                  <div className="mb-1 flex justify-between text-sm"><span className="text-slate-600">{k}</span><strong>{v}%</strong></div>
                  <div className="h-1.5 rounded-full bg-slate-200"><div className={`h-1.5 rounded-full ${weak ? "bg-coral-500" : "bg-sky-500"}`} style={{ width: `${v}%` }} /></div>
                </div>
              ))}
            </div>
            <div className="rounded-xl border-t-4 border-coral-500 bg-sky-50 p-4">
              <p className="text-[11px] font-bold uppercase tracking-wide text-slate-500">{t("Recommended next", "Дараа нь санал болгох")}</p>
              <h3 className="mt-1 text-lg font-bold">{t("Writing practice", "Бичих дасгал")}</h3>
              <p className="mt-1 text-sm text-slate-600">{t("Focus on your weakest skill.", "Хамгийн сул чадвар дээрээ төвлөр.")}</p>
            </div>
          </div>
          <p className="mt-4 text-sm text-slate-500"><span className="mr-2 text-sage-600">✓</span>{t("Your plan updates as your English improves.", "Таны англи хэл сайжрах тусам төлөвлөгөө шинэчлэгдэнэ.")}</p>
        </div>
      </section>

      <section className="border-y border-slate-200 bg-navy-50/60">
        <div className="mx-auto grid max-w-6xl grid-cols-2 gap-4 px-5 py-5 text-sm font-semibold text-navy-900 md:grid-cols-4">
          {strip.map((s) => <p key={s} className="flex items-center justify-center gap-2 text-center"><span className="text-sky-600">●</span>{s}</p>)}
        </div>
      </section>

      <section id="courses" className="mx-auto max-w-6xl px-5 py-20">
        <div className="flex flex-wrap items-end justify-between gap-4">
          <div>
            <h2 className="text-3xl font-bold tracking-tight">{t("Learn what you need, at your level.", "Хэрэгтэй зүйлээ өөрийн түвшинд сур.")}</h2>
            <p className="mt-2 text-slate-600">{t("Start with everyday English, strengthen your foundation, or work toward your IELTS goal.", "Өдөр тутмын англи хэлнээс эхэл, суурь чадвараа бэхжүүл, эсвэл IELTS зорилгоо биелүүл.")}</p>
          </div>
          <Link href="/register" className="text-sm font-semibold text-sky-600 hover:underline">{t("Not sure where to start?", "Хаанаас эхлэхээ мэдэхгүй байна уу?")}</Link>
        </div>
        <div className="mt-8 grid gap-6 md:grid-cols-3">
          {courses.map((c) => {
            const x = mn ? c.mn : c.en;
            return (
              <article key={c.href} className="card overflow-hidden">
                {/* eslint-disable-next-line @next/next/no-img-element */}
                <img src={c.img} alt="" loading="lazy" className="aspect-[4/3] w-full object-cover" />
                <div className="p-5">
                  <div className="flex items-center justify-between"><span className="chip bg-sky-50 text-sky-700">{c.tag}</span><span className="text-xs text-slate-400">{t("Self-paced", "Өөрийн хурдаар")}</span></div>
                  <h3 className="mt-3 text-xl font-bold">{x[0]}</h3>
                  <p className="mt-2 text-sm leading-relaxed text-slate-600">{x[1]}</p>
                  <div className="mt-4 flex items-center justify-between">
                    <Link href="/register" className="btn-outline">{t("Start free", "Үнэгүй эхлэх")}</Link>
                    <span className="text-xs text-slate-400">{x[2]}</span>
                  </div>
                </div>
              </article>
            );
          })}
        </div>
      </section>

      <section id="journey" className="bg-navy-50/70 py-20">
        <div className="mx-auto grid max-w-6xl gap-12 px-5 lg:grid-cols-2">
          <div>
            <p className="text-xs font-bold uppercase tracking-wide text-sky-600">{t("A plan that fits you", "Танд тохирсон төлөвлөгөө")}</p>
            <h2 className="mt-3 text-3xl font-bold tracking-tight">{t("A smarter path to your goal.", "Зорилгодоо хүрэх ухаалаг зам.")}</h2>
            <p className="mt-3 text-slate-600">{t("Instead of repeating mock tests, make steady progress through meaningful learning.", "Жишиг шалгалтыг давтахын оронд утга учиртай суралцаж тогтвортой ахиц гарга.")}</p>
            <ol className="mt-8 space-y-5">
              {steps.map(([h, p], i) => (
                <li key={h} className="flex gap-4">
                  <span className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-white text-sm font-bold text-navy-800 shadow-sm">{i + 1}</span>
                  <div><p className="font-semibold">{h}</p><p className="text-sm text-slate-600">{p}</p></div>
                </li>
              ))}
            </ol>
            <Link href="/register" className="btn-primary mt-8 px-6 py-3 text-base">{t("Find my learning path", "Суралцах замаа олох")}</Link>
          </div>
          <div className="card p-6">
            <div className="flex items-start justify-between">
              <div><p className="text-[11px] font-bold uppercase tracking-wide text-slate-500">{t("Inside a lesson", "Хичээлийн дотор")}</p><h3 className="text-xl font-bold">{t("Your daily learning module", "Өдөр бүрийн хичээлийн модуль")}</h3></div>
              <span className="chip bg-sky-50 text-sky-700">{t("Sample · B1", "Жишээ · B1")}</span>
            </div>
            <div className="mt-4 rounded-xl bg-slate-50 px-4 py-3"><p className="text-xs text-slate-500">{t("Today's topic", "Өнөөдрийн сэдэв")}</p><p className="font-semibold">{t("Talking about experiences", "Туршлагаа ярих")}</p></div>
            <ul className="mt-2 divide-y divide-slate-100">
              {module.map((m, i) => (
                <li key={m} className="flex items-center justify-between py-3 text-sm">
                  <span className="flex items-center gap-3"><span className={`flex h-6 w-6 items-center justify-center rounded-md text-xs font-bold ${i === 0 ? "bg-sage-100 text-sage-700" : "bg-sky-50 text-sky-700"}`}>{i === 0 ? "✓" : i + 1}</span>{m}</span>
                  <span className="text-xs text-slate-400">{i === 2 ? "10" : "5"} {t("min", "мин")}</span>
                </li>
              ))}
            </ul>
          </div>
        </div>
      </section>

      <section id="pricing" className="mx-auto max-w-6xl px-5 py-20">
        <div className="grid gap-10 lg:grid-cols-[.8fr_1.2fr]">
          <div>
            <p className="text-xs font-bold uppercase tracking-wide text-sky-600">{t("Membership", "Гишүүнчлэл")}</p>
            <h2 className="mt-3 text-3xl font-bold tracking-tight">{t("Choose learning, without the pressure.", "Дарамтгүйгээр суралцахаа сонго.")}</h2>
            <p className="mt-3 text-slate-600">{t("The first lesson of every level is free. Pay only for the levels you need, renew when you're ready, and get 20% off when you pay for 6 months.", "Түвшин бүрийн 1-р хичээл үнэгүй. Хэрэгтэй түвшнийхээ төлбөрийг л төлж, бэлэн болмогц сунгана. 6 сараар төлбөл 20% хөнгөлөлт.")}</p>
          </div>
          <div className="card p-6">
            {monthly.length > 0 ? (
              <ul className="grid gap-3 sm:grid-cols-2">
                {monthly.map((p) => (
                  <li key={p.code} className="rounded-xl border border-slate-200 px-4 py-3">
                    <p className="text-sm text-slate-600">{mn ? p.name_mn : p.name_en}</p>
                    <p className="mt-1 text-2xl font-bold">{p.price_mnt.toLocaleString("en-US")} <span className="text-sm font-semibold text-slate-500">₮ / {t("1 month", "1 сар")}</span></p>
                  </li>
                ))}
              </ul>
            ) : <p className="text-sm text-slate-500">…</p>}
            <Link href="/register" className="btn-primary mt-5 w-full py-3 text-base">{t("Start free", "Үнэгүй эхлэх")}</Link>
            <p className="mt-3 text-center text-sm text-slate-500">{t("No automatic payment. Renew monthly.", "Автомат төлбөргүй. Сар бүр сунгана.")}</p>
          </div>
        </div>
      </section>

      <section className="bg-navy-50/70 py-20">
        <div className="mx-auto grid max-w-6xl gap-10 px-5 lg:grid-cols-[.8fr_1.2fr]">
          <h2 className="text-3xl font-bold tracking-tight">{t("Frequently asked questions", "Түгээмэл асуултууд")}</h2>
          <div className="space-y-3">
            {faq.map(([q, a]) => (
              <details key={q} className="card group px-5 py-4">
                <summary className="cursor-pointer list-none font-semibold text-navy-800 marker:hidden">▸ {q}</summary>
                <p className="mt-3 text-sm leading-relaxed text-slate-600">{a}</p>
              </details>
            ))}
          </div>
        </div>
      </section>

      <footer className="mx-auto flex max-w-6xl flex-col gap-4 px-5 py-10 sm:flex-row sm:items-center sm:justify-between">
        <Logo />
        <div className="text-xs text-slate-500">
          <p>{t("IELTS Path is an independent preparation platform. Estimated assessment results are not official IELTS scores.", "IELTS Path нь IELTS-ийн албан ёсны байгууллага биш бие даасан бэлтгэлийн платформ. Ойролцоо үнэлгээ нь албан ёсны IELTS оноо биш.")}</p>
          <p className="mt-1">© IELTS Path · <Link href="/terms" className="underline">{t("Terms", "Нөхцөл")}</Link> · <Link href="/privacy" className="underline">{t("Privacy", "Нууцлал")}</Link></p>
        </div>
      </footer>
    </div>
  );
}
