"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import { LanguageToggle, Logo } from "@/components/ui";
import { useI18n } from "@/lib/i18n";
import { withNext } from "@/lib/next";

type Plan = { code: string; name_en: string; name_mn: string; price_mnt: number; months?: number };

const LEVELS = ["A1", "A2", "B1", "B2", "C1", "C2"];
const BUNDLE = "b2plus"; // the B1+ bundle (its code dates from when it was sold as B2+)
const IN_BUNDLE = ["b1", "b2", "c1", "c2", "ielts"];
const WRAP = "mx-auto w-full max-w-6xl px-5 sm:px-8";
const H2 = "max-w-2xl text-balance text-3xl font-bold leading-[1.12] tracking-tight sm:text-4xl lg:text-[2.875rem]";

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
  const bundle = monthly.find((p) => p.code === BUNDLE);
  const single = monthly.filter((p) => p !== bundle);
  const parts = single.filter((p) => IN_BUNDLE.includes(p.code));
  const separately = parts.length === IN_BUNDLE.length ? parts.reduce((sum, p) => sum + p.price_mnt, 0) : null;
  const mnt = (n: number) => `${n.toLocaleString("en-US")} ₮`;

  const courses = [
    { img: "/practical/v2/airport-1.webp", from: 0, to: 3, name: t("Practical English", "Хэрэглээний англи хэл"),
      text: t("Build confidence in real-life situations: travelling, shopping, work and everyday conversation.", "Аялал, дэлгүүр, ажил, өдөр тутмын яриа зэрэг бодит нөхцөлд өөртөө итгэлтэй ярьж сурна.") },
    { img: "/practical/v2/school-1.webp", from: 0, to: 5, name: t("General English", "Ерөнхий англи хэл"),
      text: t("Develop grammar, vocabulary, writing, listening and speaking with structured daily lessons.", "Дүрэм, үгсийн сан, бичих, сонсох, ярих чадвараа өдөр бүрийн системтэй хичээлээр хөгжүүлнэ.") },
    { img: "/practical/v2/office-3.webp", from: 2, to: 5, name: t("IELTS Preparation", "IELTS бэлтгэл"),
      text: t("Prepare for Academic IELTS with question types, skill-building exercises and estimated feedback.", "Асуултын төрөл, чадвар хөгжүүлэх дасгал, ойролцоо онооны үнэлгээгээр Академик IELTS-д бэлтгэнэ.") },
  ];
  const steps = [
    [t("Placement test", "Түвшин тогтоох шалгалт"), t("Find your starting level and your weak skills.", "Эхлэх түвшин, сул чадвараа олж мэднэ.")],
    [t("Your own plan", "Хувийн төлөвлөгөө"), t("Lessons are recommended from your mistakes.", "Таны алдаан дээр суурилан хичээл санал болгоно.")],
    [t("Learn", "Суралцах"), t("Grammar, vocabulary and examples, explained in Mongolian when you need it.", "Дүрэм, үгсийн сан, жишээ. Монгол тайлбартай.")],
    [t("Practise", "Дадлага хийх"), t("Interactive exercises and realistic conversations.", "Интерактив дасгал, бодит нөхцөлтэй яриа.")],
    [t("Apply", "Хэрэглэх"), t("Speak and write on your own.", "Бие даан ярьж, бичиж сурна.")],
    [t("Correct and review", "Засаж, давтах"), t("Understand your mistakes, review weak topics and move on.", "Алдаагаа ойлгож, сул сэдвээ давтаад дараагийн хичээл рүү.")],
  ];
  // On a wide screen the road turns back after step 3, so steps 4 to 6 run from right to left.
  const spot = ["", "", "", "lg:col-start-3 lg:row-start-2", "lg:col-start-2 lg:row-start-2", "lg:col-start-1 lg:row-start-2"];
  const lesson: [string, number][] = [
    [t("Grammar explanation", "Дүрмийн тайлбар"), 5], [t("Grammar practice", "Дүрмийн дасгал"), 5], [t("Writing", "Бичих"), 10],
    [t("Listening", "Сонсох"), 5], [t("Speaking", "Ярих"), 5], [t("Review and quiz", "Давтлага ба шалгалт"), 5],
  ];
  const start = signedIn ? "/dashboard" : "/register";

  return (
    <div className="overflow-x-clip bg-white text-[17px] leading-relaxed text-[#00245a]">
      <div id="top" className="relative bg-ice-200 lg:min-h-[45rem]">
        <header className={`${WRAP} relative z-10 flex items-center justify-between gap-3 py-4 sm:py-5`}>
          <Logo className="min-w-0" />
          <nav aria-label={t("Main", "Үндсэн цэс")} className="hidden gap-8 text-base font-medium lg:flex">
            <a href="#courses" className="py-2.5 hover:text-sky-700">{t("Courses", "Хичээлүүд")}</a>
            <a href="#system" className="py-2.5 hover:text-sky-700">{t("How it works", "Хэрхэн ажилладаг")}</a>
            <a href="#pricing" className="py-2.5 hover:text-sky-700">{t("Pricing", "Үнэ")}</a>
          </nav>
          <div className="flex shrink-0 items-center gap-2">
            <LanguageToggle compact />
            {signedIn ? (
              <Link href="/dashboard" className="btn-primary whitespace-nowrap">{t("Dashboard", "Самбар руу")}</Link>
            ) : (
              <>
                <Link href="/login" className="hidden px-3 py-2.5 text-base font-semibold hover:text-sky-700 sm:inline-block">{t("Sign in", "Нэвтрэх")}</Link>
                <Link href="/register" className="btn-primary hidden whitespace-nowrap text-base sm:inline-flex">{t("Start free", "Үнэгүй эхлэх")}</Link>
                <Link href="/login" className="btn-primary whitespace-nowrap px-4 sm:hidden">{t("Sign in", "Нэвтрэх")}</Link>
              </>
            )}
          </div>
        </header>

        <div className={`${WRAP} relative z-10 pt-8 lg:pb-28 lg:pt-16`}>
          <h1 className="max-w-[40rem] text-balance text-4xl font-extrabold leading-[1.08] tracking-tight sm:text-5xl lg:text-[4rem]">
            {t("Real English first. Then IELTS.", "Эхлээд жинхэнэ англи хэлээ, дараа нь IELTS.")}
          </h1>
          <p className="mt-6 max-w-[31rem] text-lg text-[#1d3d6e]">
            {t("Mock tests alone won't get you a high score. IELTS Path builds your fundamental skills and prepares you for IELTS on a personal path.",
              "Зөвхөн жишиг шалгалт давтаад өндөр оноо авахгүй. IELTS Path таны суурь чадварыг хөгжүүлж, хувийн замаар IELTS-д бэлтгэнэ.")}
          </p>
          <div className="mt-8 flex flex-wrap gap-3">
            <Link href={start} className="btn-primary px-7 py-4 text-lg">{signedIn ? t("Go to dashboard", "Хянах самбар руу") : t("Create free account", "Үнэгүй бүртгүүлэх")}</Link>
            <a href="#system" className="btn bg-white px-7 py-4 text-lg text-navy-800 hover:bg-ice-50">{t("How does it work?", "Хэрхэн ажилладаг вэ?")}</a>
          </div>
          <p className="mt-5 max-w-md text-base text-[#1d3d6e]">{t("The first lesson of every level is free. No automatic payment.", "Түвшин бүрийн 1-р хичээл үнэгүй. Автомат төлбөргүй.")}</p>
        </div>

        <div className="relative -mt-6 h-80 lg:absolute lg:inset-0 lg:mt-0 lg:h-auto">
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img src="/brand/steppe-1.webp" width={2034} height={773} fetchPriority="high" alt={t("BORO the Pallas's cat waving beside a winding road", "Замын хажууд гараа даллаж буй BORO мануул")}
            className="h-full w-full object-cover object-[87%_100%] max-lg:fade-top lg:object-[52%_60%]" />
        </div>
      </div>

      <section id="courses" className={`${WRAP} py-16 lg:py-28`}>
        <h2 className={H2}>{t("Learn what you need, at your level", "Хэрэгтэй зүйлээ өөрийн түвшинд сур")}</h2>
        <div className="mt-10 grid gap-x-8 gap-y-12 md:grid-cols-3 lg:mt-12">
          {courses.map((c) => (
            <article key={c.name} className="flex flex-col">
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img src={c.img} alt="" loading="lazy" className="aspect-[4/3] w-full rounded-3xl object-cover" />
              <h3 className="mt-6 text-2xl font-bold leading-tight tracking-tight">{c.name}</h3>
              <p className="mb-5 mt-2.5 text-ink-soft">{c.text}</p>
              <div role="img" aria-label={t(`From ${LEVELS[c.from]} to ${LEVELS[c.to]}`, `${LEVELS[c.from]}-ээс ${LEVELS[c.to]} хүртэл`)} className="mt-auto grid grid-cols-6 gap-1">
                {LEVELS.map((l, i) => {
                  const on = i >= c.from && i <= c.to;
                  return <span key={l} className={`text-sm font-semibold ${on ? "" : "text-slate-500"}`}><span className={`mb-1.5 block h-2 rounded-full ${on ? "bg-sky-500" : "bg-[#e1e8f1]"}`} />{l}</span>;
                })}
              </div>
            </article>
          ))}
        </div>
      </section>

      <section id="system" className="overflow-hidden bg-[#00245a] text-white">
        <div className={`${WRAP} py-16 lg:pb-24 lg:pt-28`}>
          <h2 className={H2}>{t("Your mistakes draw your path", "Таны алдаанаас таны зам гарна")}</h2>
          <p className="mt-4 max-w-xl text-lg text-ice-300">{t("Find your level, practise more where you are weak, correct it and move forward.", "Түвшингээ тогтоолгоод, сул талдаа илүү дасгал хийж, засаад урагшилна.")}</p>
          <div className="relative mt-12 lg:mt-16">
            <svg aria-hidden width="1088" height="320" viewBox="0 0 1088 320" className="absolute left-0 top-0 hidden overflow-visible lg:block">
              <path d="M-900 32 H940 A128 128 0 0 1 940 288 H-900" fill="none" stroke="#0b4a9e" strokeWidth="64" />
              <path d="M-900 32 H940 A128 128 0 0 1 940 288 H-900" fill="none" stroke="#fff" strokeWidth="3" strokeDasharray="22 20" opacity=".75" />
            </svg>
            <ol className="relative grid lg:auto-rows-[minmax(16rem,auto)] lg:grid-cols-3 lg:gap-x-8">
              {steps.map(([title, text], i) => (
                <li key={i} className={`relative grid grid-cols-[4rem_1fr] gap-x-5 pb-9 last:pb-0 lg:block lg:pb-0 ${spot[i]}`}>
                  {i < steps.length - 1 && <span aria-hidden className="absolute -bottom-8 left-4 top-8 flex w-8 justify-center bg-road lg:hidden"><span className="border-l-2 border-dashed border-white/70" /></span>}
                  <span className={`relative row-span-2 grid h-16 w-16 place-items-center rounded-full font-display text-2xl font-bold ${i === steps.length - 1 ? "bg-coral-500 text-[#00245a]" : "bg-white text-navy-800"}`}>{i + 1}</span>
                  <h3 className="mt-1.5 text-xl font-semibold leading-tight lg:mt-6">{title}</h3>
                  <p className="mt-2 max-w-[17rem] text-ice-300">{text}</p>
                </li>
              ))}
            </ol>
          </div>
        </div>
      </section>

      <section id="journey" className={`${WRAP} py-16 lg:py-28`}>
        <h2 className={H2}>{t("One module takes 35 minutes", "Нэг модуль 35 минут")}</h2>
        <p className="mt-4 max-w-xl text-lg text-ink-soft">{t("Every module has the same six steps. Sample topic: talking about experiences, B1.", "Модуль бүр ижил 6 алхамтай. Жишээ сэдэв: Туршлагаа ярих, B1.")}</p>
        <ol className="mt-10 grid gap-1.5 lg:grid-cols-[5fr_5fr_9fr_5fr_5fr_6fr]">
          {lesson.map(([name, min]) => (
            <li key={name} className={`flex justify-between gap-5 rounded-2xl p-4 lg:flex-col ${min > 5 ? "bg-navy-800 text-white" : "bg-ice-100"}`}>
              <span className="font-semibold leading-snug">{name}</span>
              <span className={`shrink-0 text-[15px] ${min > 5 ? "text-ice-300" : "text-ink-soft"}`}>{min} {t("min", "мин")}</span>
            </li>
          ))}
        </ol>
      </section>

      <section id="pricing" className="bg-ice-50">
        <div className={`${WRAP} py-16 lg:py-28`}>
          <h2 className={H2}>{t("Pay only for the level you need", "Хэрэгтэй түвшнийхээ төлбөрийг л төл")}</h2>
          <p className="mt-4 max-w-2xl text-lg text-ink-soft">{t("The first lesson of every level and IELTS skill is free, and so is one IELTS Listening section. Get 20% off when you pay for 6 months.", "Түвшин болон IELTS чадвар бүрийн 1-р хичээл, IELTS сонсох тестийн 1 хэсэг үнэгүй. 6 сараар төлбөл 20% хөнгөлөлттэй.")}</p>
          {monthly.length > 0 ? (
            <div className={`mt-10 grid gap-6 ${bundle ? "lg:grid-cols-[1fr_1.6fr]" : ""}`}>
              {bundle && (
                <div className="flex flex-col rounded-3xl bg-navy-800 p-6 text-white sm:p-9">
                  <h3 className="text-[1.75rem] font-bold leading-tight">{t("B1+ bundle", "B1+ багц")}</h3>
                  <p className="mt-2.5 text-ice-300">{t("B1, B2, C1, C2 and IELTS, all included.", "B1, B2, C1, C2 болон IELTS бүгд багтсан.")}</p>
                  <p className="mt-8 whitespace-nowrap font-display text-[2.75rem] font-extrabold leading-none tracking-tight sm:text-6xl lg:text-[3.25rem]">{mnt(bundle.price_mnt)}</p>
                  <p className="mb-8 mt-3 text-ice-300">{t("For 1 month.", "1 сар.")}{separately !== null && separately > bundle.price_mnt && ` ${t(`Bought separately: ${mnt(separately)}.`, `Тусад нь авбал ${mnt(separately)}.`)}`}</p>
                  <Link href={payHref(bundle.code)} prefetch={false} className="btn-coral mt-auto py-4 text-lg">{t("Pay with QPay", "QPay-ээр төлөх")}</Link>
                </div>
              )}
              <ul className="divide-y divide-[#dce6f2] rounded-3xl bg-white px-5 py-3 sm:px-8 sm:py-4">
                {single.map((p) => {
                  const name = mn ? p.name_mn : p.name_en;
                  return (
                    <li key={p.code} className="flex items-center gap-3 py-3">
                      <span className="min-w-0 flex-1 text-base font-semibold leading-snug sm:text-lg">{name}</span>
                      <span className="whitespace-nowrap font-display text-base font-bold sm:text-xl">{mnt(p.price_mnt)}</span>
                      <Link href={payHref(p.code)} prefetch={false} aria-label={t(`Pay for ${name} with QPay`, `${name}: QPay-ээр төлөх`)} className="btn-soft max-sm:px-4 sm:text-base">{t("Pay", "Төлөх")}</Link>
                    </li>
                  );
                })}
              </ul>
            </div>
          ) : <div aria-hidden className="mt-10 h-96 rounded-3xl bg-white" />}
          <p className="mt-6 text-ink-soft">{t("Prices are for 1 month. No automatic payment: you renew when you're ready.", "Үнэ 1 сарынх. Автомат төлбөргүй, бэлэн болмогцоо өөрөө сунгана.")}</p>
        </div>
      </section>

      <footer className={`${WRAP} flex flex-col justify-between gap-6 py-12 sm:flex-row sm:gap-12`}>
        <Logo className="self-start" />
        <div className="max-w-xl text-[15px] text-ink-soft">
          <p>{t("IELTS Path is not affiliated with the official IELTS partners. AI band estimates are not official IELTS scores.", "IELTS Path нь IELTS-ийн албан ёсны байгууллага биш. AI-ийн онооны тооцоо албан ёсны IELTS оноо биш.")}</p>
          <p className="mt-3 flex gap-6"><Link href="/terms" className="text-sky-700 underline underline-offset-2">{t("Terms", "Нөхцөл")}</Link><Link href="/privacy" className="text-sky-700 underline underline-offset-2">{t("Privacy", "Нууцлал")}</Link></p>
        </div>
      </footer>
    </div>
  );
}
