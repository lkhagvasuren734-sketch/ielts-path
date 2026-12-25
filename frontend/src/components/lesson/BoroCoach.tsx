"use client";

import type { ExerciseResult } from "@/lib/types";

/** Optional local coaching. No provider call, audio, student data upload or score change. */
export function BoroCoach({ skill, result, lang }: { skill: string; result: ExerciseResult | null; lang: string }) {
  const mn = lang === "mn";
  const tips: Record<string, [string, string]> = {
    grammar: ["Try one example about your real life before you check the rule.", "Дүрмээ шалгахын өмнө бодит амьдралтай холбоотой нэг жишээ зохио."],
    reading: ["When an answer is uncertain, find the evidence. A matching keyword alone is not enough.", "Хариулт эргэлзээтэй бол нотолгоог ол. Зөвхөн ижил үг таарах нь хангалтгүй."],
    writing: ["Write your own idea first, then check the sentence structure. Aim for clarity, not fancy words.", "Эхлээд санаагаа өөрийн үгээр бичээд өгүүлбэрийн бүтцийг шалга. Ойлгомжтой байдал чухал."],
    speaking: ["Take a breath and say your idea in your own words. Pauses are fine; focus on meaning.", "Тайван амьсгаа аваад санаагаа өөрийн үгээр хэл. Түр завсарлахад зүгээр, утгыг чухалчил."],
    vocabulary: ["Choose three words you could use this week and try them in real sentences.", "Энэ долоо хоногт хэрэглэж болох гурван үг сонгоод бодит өгүүлбэр зохио."],
  };
  const fallback: [string, string] = ["Try the task before looking at any examples, then notice one thing you can improve.", "Эхлээд өөрөө оролдоод, дараа нь сайжруулах нэг зүйлээ ол."];
  const missed = result?.results.filter(r => r.is_correct === false).length ?? 0;
  const tip: [string, string] = result && missed > 0
    ? ["Pick one mistake and read its explanation. If a quick practice question is available, try it before doing the exercise again.", "Нэг алдаагаа сонгож тайлбарыг унш. Бататгах дасгал байвал дахин оролдохын өмнө хий."]
    : result?.lesson_status === "completed"
      ? ["Nice work. Before your next lesson, recall one useful phrase without looking back.", "Сайн байна. Дараагийн хичээлээс өмнө хэрэгтэй нэг хэллэгээ харалгүй санахыг оролд."]
      : tips[skill] ?? fallback;
  return (
    <details className="mb-4 rounded-2xl border border-slate-200 bg-white px-4 py-3">
      <summary className="cursor-pointer text-sm font-semibold text-navy-900 focus-visible:outline-2 focus-visible:outline-navy-700">
        {mn ? "BORO-гийн суралцах зөвлөгөө" : "BORO's study tip"}
      </summary>
      <p className="mt-2 text-sm leading-relaxed text-slate-700">{tip[mn ? 1 : 0]}</p>
    </details>
  );
}
