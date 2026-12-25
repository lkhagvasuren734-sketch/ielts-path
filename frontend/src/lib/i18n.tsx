"use client";

import { createContext, useCallback, useContext, useEffect, useState, type ReactNode } from "react";
import type { Lang } from "./types";

const dict = {
  "nav.dashboard": { en: "Dashboard", mn: "Хянах самбар" },
  "nav.learning": { en: "My Learning", mn: "Миний сургалт" },
  "nav.grammar": { en: "Grammar", mn: "Дүрэм" },
  "nav.vocabulary": { en: "Vocabulary", mn: "Үгсийн сан" },
  "nav.writing": { en: "Writing", mn: "Бичих" },
  "nav.listening": { en: "Listening", mn: "Сонсох" },
  "nav.practical": { en: "Practical English", mn: "Хэрэглээний англи" },
  "nav.leveltest": { en: "Level test", mn: "Түвшин тогтоох" },
  "nav.speaking": { en: "Speaking", mn: "Ярих" },
  "nav.reading": { en: "Reading", mn: "Унших" },
  "nav.ielts": { en: "IELTS Practice", mn: "IELTS дасгал" },
  "nav.ieltsTests": { en: "IELTS Tests", mn: "IELTS тест" },
  "nav.levels": { en: "Level guide", mn: "Түвшний тайлбар" },
  "nav.goalPlan": { en: "My plan", mn: "Миний төлөвлөгөө" },
  "nav.feedback": { en: "Feedback", mn: "Санал хүсэлт" },
  "nav.progress": { en: "Progress", mn: "Ахиц" },
  "nav.membership": { en: "Membership", mn: "Гишүүнчлэл" },
  "nav.profile": { en: "Profile", mn: "Профайл" },
  "nav.admin": { en: "Admin", mn: "Админ" },
  "tab.dashboard": { en: "Home", mn: "Самбар" },
  "tab.learning": { en: "Lessons", mn: "Хичээл" },
  "tab.vocabulary": { en: "Words", mn: "Үгс" },
  "tab.ielts": { en: "IELTS", mn: "IELTS" },
  "load.failed": { en: "This page could not be loaded.", mn: "Хуудсыг ачаалж чадсангүй." },
  "load.failedHint": { en: "Check your internet connection. If the site was asleep, it needs about a minute to wake up.", mn: "Интернэт холболтоо шалгана уу. Сайт унтаа байсан бол сэрэхэд 1 минут орчим болно." },
  "load.slow": { en: "The site is waking up. This can take about a minute.", mn: "Сайт сэрж байна. 1 минут орчим болж магадгүй." },
  "load.retry": { en: "Try again", mn: "Дахин оролдох" },
  "gate.title": { en: "This part is for members", mn: "Энэ хэсэг гишүүдэд нээлттэй" },
  "gate.plans": { en: "See the plans", mn: "Багцуудыг харах" },
  "gate.free": { en: "Go to the free lessons", mn: "Үнэгүй хичээл рүү" },
  "nav.more": { en: "More", mn: "Бусад" },
  "auth.login": { en: "Sign in", mn: "Нэвтрэх" },
  "auth.register": { en: "Create account", mn: "Бүртгүүлэх" },
  "auth.logout": { en: "Sign out", mn: "Гарах" },
  "auth.email": { en: "Email", mn: "Имэйл" },
  "auth.password": { en: "Password", mn: "Нууц үг" },
  "auth.name": { en: "Full name", mn: "Овог нэр" },
  "auth.passwordHint": { en: "At least 8 characters, with a letter and a number.", mn: "Дор хаяж 8 тэмдэгт, үсэг ба тоо агуулсан байна." },
  "auth.noAccount": { en: "New to IELTS Path?", mn: "IELTS Path-д шинэ үү?" },
  "auth.haveAccount": { en: "Already have an account?", mn: "Бүртгэлтэй юу?" },
  "auth.trialNote": { en: "The first lesson of every level is free. No card needed, never charged automatically.",
                      mn: "Түвшин бүрийн 1-р хичээл үнэгүй. Карт шаардахгүй, автоматаар төлбөр хасахгүй." },
  "auth.google": { en: "Continue with Google", mn: "Google-ээр үргэлжлүүлэх" },
  "auth.or": { en: "or", mn: "эсвэл" },
  "trial.left": { en: "Free trial: {t} left", mn: "Үнэгүй туршилт: {t} үлдсэн" },
  "trial.expired": { en: "The first lesson of every level and IELTS skill is free. Choose a plan to unlock the rest. Your progress is saved.", mn: "Түвшин болон IELTS чадвар бүрийн 1-р хичээл үнэгүй. Бусдыг нээхийн тулд багц сонгоно уу. Таны ахиц хадгалагдсан." },
  "trial.expiredShort": { en: "The first lesson of every level is free.", mn: "Түвшин бүрийн 1-р хичээл үнэгүй." },
  "trial.subscribe": { en: "View membership", mn: "Гишүүнчлэл харах" },
  "common.loading": { en: "Loading…", mn: "Ачаалж байна…" },
  "common.save": { en: "Save", mn: "Хадгалах" },
  "common.continue": { en: "Continue", mn: "Үргэлжлүүлэх" },
  "common.back": { en: "Back", mn: "Буцах" },
  "common.next": { en: "Next", mn: "Дараах" },
  "common.minutes": { en: "min", mn: "мин" },
  "common.error": { en: "Something went wrong. Please try again.", mn: "Алдаа гарлаа. Дахин оролдоно уу." },
  "common.saved": { en: "Saved", mn: "Хадгалагдлаа" },
  "lesson.locked.complete_previous": { en: "Complete the previous lesson first", mn: "Өмнөх хичээлээ дуусгана уу" },
  "lesson.locked.subscription_required": { en: "Opens after payment", mn: "Төлбөр төлж хичээл нээгдэнэ" },
  "lesson.locked.level_locked": { en: "Pass the previous level exam first", mn: "Өмнөх түвшний шалгалтад тэнцэнэ үү" },
  "lesson.locked.placement_required": { en: "Take the placement test first", mn: "Эхлээд түвшин тогтоох шалгалт өгнө үү" },
  "lesson.check": { en: "Check answers", mn: "Хариулт шалгах" },
  "lesson.unanswered": { en: "{n} left to answer", mn: "{n} асуултад хариулаагүй байна" },
  "lesson.tryAgain": { en: "Try again", mn: "Дахин оролдох" },
  "lesson.correct": { en: "Correct", mn: "Зөв" },
  "lesson.incorrect": { en: "Not quite", mn: "Буруу" },
  "lesson.answer": { en: "Correct answer", mn: "Зөв хариулт" },
  "lesson.completed": { en: "Lesson completed!", mn: "Хичээл дууслаа!" },
  "lesson.extraPractice": { en: "You need {p}% to pass. Review the explanations and try again.",
                            mn: "Тэнцэхийн тулд {p}% авах шаардлагатай. Тайлбарыг уншаад дахин оролдоорой." },
  "lesson.nextLesson": { en: "Next lesson", mn: "Дараагийн хичээл" },
  "lesson.submitted": { en: "Submitted. Feedback will appear in your Writing / Speaking history.",
                        mn: "Илгээгдлээ. Үнэлгээ Бичих / Ярих хэсгийн түүхэнд харагдана." },
  "lesson.listen": { en: "Play recording", mn: "Бичлэг тоглуулах" },
  "lesson.leadIn": { en: "Get ready. The recording starts in {n} seconds.", mn: "Бэлдээрэй. Бичлэг {n} секундын дараа эхэлнэ." },
  "lesson.ttsNote": { en: "Preview voice (synthesised). Studio recordings will replace this.",
                      mn: "Түр хиймэл дуу хоолой. Студийн бичлэгээр солигдоно." },
  "lesson.playsLeft": { en: "{n} plays left", mn: "{n} удаа үлдсэн" },
  "lesson.words": { en: "words", mn: "үг" },
  "lesson.minWords": { en: "Minimum {n} words", mn: "Хамгийн багадаа {n} үг" },
  "lesson.record": { en: "Start speaking", mn: "Ярьж эхлэх" },
  "lesson.stop": { en: "Stop", mn: "Зогсоох" },
  "lesson.transcriptPlaceholder": { en: "Your words will appear here. You can also type your answer.",
                                    mn: "Таны хэлсэн үгс энд гарна. Мөн бичиж хариулж болно." },
  "lesson.transcribing": { en: "Turning your recording into text…", mn: "Бичлэгийг бичвэр болгож байна…" },
  "lesson.transcribeFailed": { en: "Could not turn the recording into text. Try again or type your answer.", mn: "Бичлэгийг бичвэр болгож чадсангүй. Дахин оролдох эсвэл бичиж хариулна уу." },
  "lesson.micDenied": { en: "The microphone is not available. Allow it in your browser or type your answer.", mn: "Микрофон ашиглах боломжгүй байна. Браузертаа зөвшөөрөх эсвэл бичиж хариулна уу." },
} as const;

export type DictKey = keyof typeof dict;

type Ctx = { lang: Lang; setLang: (l: Lang) => void; locked: boolean; setLocked: (v: boolean) => void; t: (k: DictKey, vars?: Record<string, string | number>) => string;
             pick: (en?: string | null, mn?: string | null) => string };
const I18nContext = createContext<Ctx | null>(null);

export function I18nProvider({ children, initial = "mn" }: { children: ReactNode; initial?: Lang }) {
  const [chosen, setLangState] = useState<Lang>(initial);
  const [locked, setLocked] = useState(false); // B2+ students: the server sends no Mongolian, and the interface stays English too
  const lang: Lang = locked ? "en" : chosen;
  useEffect(() => {
    const saved = window.localStorage.getItem("ip_lang");
    if (saved === "en" || saved === "mn") setLangState(saved);
  }, []);
  useEffect(() => { document.documentElement.lang = lang; }, [lang]);
  const setLang = useCallback((l: Lang) => { setLangState(l); window.localStorage.setItem("ip_lang", l); }, []);
  const t = useCallback((k: DictKey, vars?: Record<string, string | number>) => {
    let s: string = dict[k]?.[lang] ?? k;
    if (vars) for (const [a, b] of Object.entries(vars)) s = s.replace(`{${a}}`, String(b));
    return s;
  }, [lang]);
  const pick = useCallback((en?: string | null, mn?: string | null) => (lang === "mn" ? mn || en : en || mn) ?? "", [lang]);
  return <I18nContext.Provider value={{ lang, setLang, locked, setLocked, t, pick }}>{children}</I18nContext.Provider>;
}

export function useI18n() {
  const c = useContext(I18nContext);
  if (!c) throw new Error("useI18n outside provider");
  return c;
}

/** General-English courses from B2 up are English only: same context, but the language is fixed to English. */
export const ENGLISH_ONLY_COURSES = new Set(["general-b2", "general-c1", "general-c2"]);

export function englishView(c: Ctx): Ctx {
  const t = (k: DictKey, vars?: Record<string, string | number>) => {
    let s: string = dict[k]?.en ?? k;
    if (vars) for (const [a, b] of Object.entries(vars)) s = s.replace(`{${a}}`, String(b));
    return s;
  };
  return { ...c, lang: "en", t, pick: (en, mn) => (en || mn) ?? "" };
}

export function EnglishOnly({ children }: { children: ReactNode }) {
  const c = useI18n();
  return <I18nContext.Provider value={englishView(c)}>{children}</I18nContext.Provider>;
}
