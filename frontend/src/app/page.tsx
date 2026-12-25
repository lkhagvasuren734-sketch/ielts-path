"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import { LanguageToggle, Logo } from "@/components/ui";
import { useI18n } from "@/lib/i18n";
import { withNext } from "@/lib/next";

type Plan = { code: string; name_en: string; name_mn: string; price_mnt: number; months?: number };

const LEVELS = ["A1", "A2", "B1", "B2", "C1", "C2"];

export default function Landing() {
  const { lang } = useI18n();
  const mn = lang === "mn";
  const t = (en: string, m: string) => (mn ? m : en);
  const [plans, setPlans] = useState<Plan[]>([]);
  const [signedIn, setSignedIn] = useState<boolean | null>(null); // null until the check answers
  useEffect(() => { api.get("/auth/me").then(() => setSignedIn(true)).catch(() => setSignedIn(false)); }, []);
  // Opens the QPay QR code for the plan; visitors without an account create one first and then land on it.
  const payHref = (code: string) => {
    const to = `/membership?plan=${encodeURIComponent(code)}&pay=1`;
    return signedIn === false ? withNext("/register", to) : to;
  };
  useEffect(() => { api.get<Plan[]>("/billing/plans").then(setPlans).catch(() => {}); }, []);
  const monthly = plans.filter((p) => !p.months || p.months === 1);

  const features = [
    [t("Adaptive learning path", "Хувийн суралцах зам"), t("Your path is built from your placement results and updated as you learn — more practice where you are weakest.", "Түвшин тогтоох шалгалтын үр дүнгээр зам тань гарч, суралцах явцад шинэчлэгдэнэ — сул талдаа илүү дасгал.")],
    [t("Real foundations", "Бат бөх суурь"), t("Structured General English from A1 to C2: grammar, vocabulary, writing, listening and speaking.", "A1-ээс C2 хүртэл системтэй ерөнхий англи хэл: дүрэм, үгсийн сан, бичих, сонсох, ярих.")],
    [t("IELTS Academic preparation", "IELTS Академик бэлтгэл"), t("All four skills with IELTS question types and estimated band feedback (not an official score).", "Дөрвөн чадвар, IELTS-ийн асуултын төрлүүд, ойролцоо онооны үнэлгээ (албан ёсны оноо биш).")],
    [t("Explanations in Mongolian", "Монгол тайлбартай"), t("Learn in English, with clear Mongolian explanations whenever you need them.", "Англиар суралцаж, хэрэгтэй үедээ Монгол хэлээр тодорхой тайлбар авна.")],
  ];
  const courses = [
    { img: "/practical/v2/airport-1.webp", tag: "A1–B2", en: ["Practical English", "Build confidence in real-life situations: travelling, shopping, work and everyday conversation.", "Everyday English"],
      mn: ["Хэрэглээний англи хэл", "Аялал, дэлгүүр, ажил, өдөр тутмын яриа зэрэг бодит нөхцөлд өөртөө итгэлтэй ярьж сурна.", "Өдөр тутмын англи"], href: "/practical" },
    { img: "/practical/v2/school-1.webp", tag: "A1–C2", en: ["General English", "Develop grammar, vocabulary, writing, listening and speaking with structured daily lessons.", "Core English skills"],
      mn: ["Ерөнхий англи хэл", "Дүрэм, үгсийн сан, бичих, сонсох, ярих чадвараа өдөр бүрийн системтэй хичээлээр хөгжүүлнэ.", "Үндсэн чадвар"], href: "/learning" },
    { img: "/practical/v2/office-3.webp", tag: "B1–C2", en: ["IELTS Preparation", "Prepare for Academic IELTS with question types, skill-building exercises and estimated feedback.", "Exam skills"],
      mn: ["IELTS бэлтгэл", "Асуултын төрөл, чадвар хөгжүүлэх дасгал, ойролцоо онооны үнэлгээгээр Академик IELTS-д бэлтгэнэ.", "Шалгалтын чадвар"], href: "/ielts-tests" },
  ];
  const module = [
    t("Grammar explanation", "Дүрмийн тайлбар"), t("Grammar practice", "Дүрмийн дасгал"), t("Writing", "Бичих"),
    t("Listening", "Сонсох"), t("Speaking", "Ярих"), t("Review & quiz", "Давтлага ба шалгалт"),
  ];
  return (
    <div className="bg-white text-navy-900">
      <header className="sticky top-0 z-20 border-b border-slate-200 bg-white/95 backdrop-blur">
        <div className="mx-auto flex max-w-6xl items-center justify-between gap-2 px-4 py-3 sm:gap-4 sm:px-5">
          <Logo />
          <nav className="hidden items-center gap-7 text-sm font-medium text-slate-600 md:flex">
            <a href="#courses" className="hover:text-sky-600">{t("Courses", "Хичээлүүд")}</a>
            <a href="#system" className="hover:text-sky-600">{t("How it works", "Хэрхэн ажилладаг")}</a>
            <a href="#pricing" className="hover:text-sky-600">{t("Pricing", "Үнэ")}</a>
          </nav>
          <div className="flex items-center gap-2 sm:gap-3">
            <LanguageToggle compact />
            {signedIn ? (
              <Link href="/dashboard" className="btn-primary">{t("Go to dashboard", "Хянах самбар руу")}</Link>
            ) : (
              <>
                <Link href="/login" className="hidden px-2 text-sm font-semibold hover:text-sky-600 sm:inline-block">{t("Sign in", "Нэвтрэх")}</Link>
                <Link href="/register" className="btn-primary whitespace-nowrap px-3 sm:px-4"><span className="sm:hidden">{t("Join", "Эхлэх")}</span><span className="hidden sm:inline">{t("Start free", "Үнэгүй эхлэх")}</span></Link>
              </>
            )}
          </div>
        </div>
      </header>

      <section className="mx-auto grid max-w-6xl items-center gap-12 px-5 pb-16 pt-12 lg:grid-cols-[.92fr_1.08fr] lg:pt-16">
        <div>
          <span className="chip bg-sky-50 text-sky-700">{t("First lesson of every level is free", "Түвшин бүрийн 1-р хичээл үнэгүй")}</span>
          <h1 className="mt-4 text-4xl font-extrabold leading-[1.08] tracking-tight sm:text-5xl lg:text-6xl">
            {mn ? "Эхлээд жинхэнэ англи хэлээ," : "Real English first."}
            <span className="block text-sky-600">{mn ? "дараа нь IELTS." : "Then IELTS."}</span>
          </h1>
          <p className="mt-6 max-w-xl text-lg leading-relaxed text-slate-600">
            {t("Mock tests alone won't get you a high score. IELTS Path builds your fundamental skills and prepares you for IELTS on a personal path.",
              "Зөвхөн жишиг шалгалт давтаад өндөр оноо авахгүй. IELTS Path таны суурь чадварыг хөгжүүлж, хувийн замаар IELTS-д бэлтгэнэ.")}
          </p>
          <div className="mt-8 flex flex-wrap gap-3">
            <Link href="/register" className="btn-primary px-6 py-3 text-base">{t("Create free account", "Үнэгүй бүртгүүлэх")}</Link>
            <Link href="/login" className="btn-outline px-6 py-3 text-base">{t("Sign in", "Нэвтрэх")}</Link>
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
            <span className="chip shrink-0 whitespace-nowrap bg-sky-50 text-sky-700">B1 {t("Intermediate", "Дунд шат")}</span>
          </div>
          <ol className="relative mt-6 grid grid-cols-6 text-center text-xs font-semibold">
            <div className="absolute left-[8%] right-[8%] top-3 h-0.5 bg-slate-200" />
            <div className="absolute left-[8%] top-3 h-0.5 w-[34%] bg-navy-800" />
            {LEVELS.map((l, i) => (
              <li key={l} className="relative">
                <span className={`mx-auto flex h-6 w-6 items-center justify-center rounded-full border-2 text-[11px] ${i < 2 ? "border-navy-800 bg-navy-800 text-white" : i === 2 ? "border-navy-800 bg-white text-navy-800 ring-4 ring-navy-100" : "border-slate-300 bg-white text-slate-300"}`}>{i < 2 ? "✓" : ""}</span>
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
        <div className="mx-auto grid max-w-6xl gap-4 px-5 py-8 sm:grid-cols-2 lg:grid-cols-4">
          {features.map(([h, body]) => (
            <div key={h} className="card p-5"><h3 className="font-semibold text-navy-900">{h}</h3><p className="mt-1.5 text-sm text-slate-600">{body}</p></div>
          ))}
        </div>
      </section>

      <section id="courses" className="mx-auto max-w-6xl px-5 py-14 sm:py-20">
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

      <section id="system" className="mx-auto max-w-6xl px-5 py-14 sm:py-20">
        <h2 className="text-3xl font-bold tracking-tight">{t("New learning system", "Шинэ суралцах систем")}</h2>
        <div className="mt-8 grid gap-3 sm:mt-10 sm:grid-cols-2 sm:gap-4 lg:grid-cols-3">
          {([
            [t("Placement assessment", "Түвшин тогтоох шалгалт"), t("Identify the learner's starting point and weak skills.", "Суралцагчийн эхлэх түвшин, сул чадваруудыг тодорхойлно.")],
            [t("Personalized learning plan", "Хувийн суралцах төлөвлөгөө"), t("Recommend lessons based on individual mistakes.", "Хувь хүний алдаан дээр суурилан хичээл санал болгоно.")],
            [t("Learn", "Суралцах"), t("Grammar, vocabulary, explanations and examples.", "Дүрэм, үгсийн сан, тайлбар, жишээ.")],
            [t("Practise", "Дадлага хийх"), t("Interactive exercises and realistic conversations.", "Интерактив дасгал, бодит нөхцөлтэй яриа.")],
            [t("Apply", "Хэрэглэх"), t("Independent speaking and writing.", "Бие даан ярих, бичих.")],
            [t("Feedback and review", "Санал хүсэлт ба давтлага"), t("Correct mistakes and review weak topics.", "Алдаагаа засаж, сул сэдвүүдээ давтана.")],
          ] as const).map(([title, text], i) => (
            <div key={title} className="card flex gap-4 p-4 sm:block sm:p-6">
              <span className="flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-sky-50 text-sm font-bold text-sky-700">{i + 1}</span>
              <div>
                <h3 className="font-bold sm:mt-4 sm:text-lg">{title}</h3>
                <p className="mt-1 text-sm leading-relaxed text-slate-600 sm:mt-1.5">{text}</p>
              </div>
            </div>
          ))}
        </div>
      </section>

      <section id="journey" className="bg-navy-50/70 py-14 sm:py-20">
        <div className="mx-auto grid max-w-6xl gap-12 px-5 lg:grid-cols-2">
          <div>
            <h2 className="text-3xl font-bold tracking-tight">{t("Every module, six steps", "Модуль бүр 6 алхамтай")}</h2>
            <p className="mt-3 text-slate-600">{t("Grammar explanation, exercises, writing, listening, speaking and a short revision check.", "Дүрмийн тайлбар, дасгал, бичих, сонсох, ярих, богино давтлага ба шалгалт.")}</p>
            <Link href="/register" className="btn-primary mt-8 px-6 py-3 text-base">{t("Create free account", "Үнэгүй бүртгүүлэх")}</Link>
          </div>
          <div className="card p-6">
            <div className="flex items-start justify-between">
              <div><p className="text-[11px] font-bold uppercase tracking-wide text-slate-500">{t("Inside a lesson", "Хичээлийн дотор")}</p><h3 className="text-xl font-bold">{t("Your daily learning module", "Өдөр бүрийн хичээлийн модуль")}</h3></div>
              <span className="chip shrink-0 whitespace-nowrap bg-sky-50 text-sky-700">{t("Sample · B1", "Жишээ · B1")}</span>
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

      <section id="pricing" className="mx-auto max-w-6xl px-5 py-14 sm:py-20">
        <div className="grid gap-10 lg:grid-cols-[.8fr_1.2fr]">
          <div>
            <h2 className="text-3xl font-bold tracking-tight">{t("IELTS PATH membership", "IELTS PATH гишүүнчлэл")}</h2>
            <p className="mt-3 text-slate-600">{t("The first lesson of every level and IELTS skill is free, and so is one IELTS Listening section. Pay only for the levels you need, renew when you're ready, and get 20% off when you pay for 6 months.", "Түвшин болон IELTS чадвар бүрийн 1-р хичээл, IELTS сонсох тестийн 1 хэсэг үнэгүй. Хэрэгтэй түвшнийхээ төлбөрийг л төлж, бэлэн болмогц сунгана. 6 сараар төлбөл 20% хөнгөлөлт.")}</p>
          </div>
          <div className="card p-6">
            {monthly.length > 0 ? (
              <ul className="grid gap-3 sm:grid-cols-2">
                {monthly.map((p) => (
                  <li key={p.code}>
                    <Link href={payHref(p.code)} prefetch={false} className="group block h-full rounded-xl border border-slate-200 px-4 py-3 transition hover:border-sky-500 hover:bg-sky-50 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-sky-500">
                    <p className="text-sm text-slate-600">{mn ? p.name_mn : p.name_en}</p>
                    <p className="mt-1 text-2xl font-bold">{p.price_mnt.toLocaleString("en-US")} <span className="text-sm font-semibold text-slate-500">₮ / {t("1 month", "1 сар")}</span></p>
                    <p className="mt-2 text-sm font-semibold text-sky-600 group-hover:underline">{t("Pay with QPay", "QPay-ээр төлөх")} <span aria-hidden>→</span></p>
                    </Link>
                  </li>
                ))}
              </ul>
            ) : <p className="text-sm text-slate-500">…</p>}
            <Link href="/register" className="btn-primary mt-5 w-full py-3 text-base">{t("Start free", "Үнэгүй эхлэх")}</Link>
            <p className="mt-3 text-center text-sm text-slate-500">{t("No automatic payment. Renew monthly.", "Автомат төлбөргүй. Сар бүр сунгана.")}</p>
          </div>
        </div>
      </section>

      <footer className="mx-auto flex max-w-6xl flex-col gap-4 px-5 py-10 sm:flex-row sm:items-center sm:justify-between">
        <Logo />
        <div className="text-xs text-slate-500">
          <p>{t("IELTS Path is not affiliated with the official IELTS partners. AI band estimates are not official IELTS scores.", "IELTS Path нь IELTS-ийн албан ёсны байгууллага биш. AI-ийн онооны тооцоо албан ёсны IELTS оноо биш.")}</p>
          <p className="mt-1">© IELTS Path · <Link href="/terms" className="underline">{t("Terms", "Нөхцөл")}</Link> · <Link href="/privacy" className="underline">{t("Privacy", "Нууцлал")}</Link></p>
        </div>
      </footer>
    </div>
  );
}
