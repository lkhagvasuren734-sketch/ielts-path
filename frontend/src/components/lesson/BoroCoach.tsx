"use client";

import type { ReactNode } from "react";
import type { ExerciseResult } from "@/lib/types";

function Boro({ happy = false, tone, title, children, live = false }: { happy?: boolean; tone: string; title: string; children: ReactNode; live?: boolean }) {
  return (
    <div className="flex items-start gap-3 sm:gap-4" role={live ? "status" : undefined}>
      {/* eslint-disable-next-line @next/next/no-img-element */}
      <img src={happy ? "/brand/boro-happy-1.webp" : "/brand/boro-stern-1.webp"} alt="" width={320} height={320} className="h-16 w-16 shrink-0 rounded-full object-cover sm:h-24 sm:w-24" />
      <div className={`min-w-0 flex-1 rounded-3xl rounded-tl-md px-5 py-4 sm:px-6 sm:py-5 ${tone}`}>
        <p className="font-display text-lg font-bold leading-snug text-navy-900">{title}</p>
        <p className="mt-1 leading-relaxed text-[#1d3d6e]">{children}</p>
      </div>
    </div>
  );
}

/** Optional local coaching. No provider call, audio, student data upload or score change. */
export function BoroCoach({ skill, lang }: { skill: string; lang: string }) {
  const mn = lang === "mn";
  const tips: Record<string, [string, string]> = {
    grammar: ["Try one example about your real life before you check the rule.", "Дүрмээ шалгахын өмнө бодит амьдралтай холбоотой нэг жишээ зохио."],
    reading: ["When an answer is uncertain, find the evidence. A matching keyword alone is not enough.", "Хариулт эргэлзээтэй бол нотолгоог ол. Зөвхөн ижил үг таарах нь хангалтгүй."],
    writing: ["Write your own idea first, then check the sentence structure. Aim for clarity, not fancy words.", "Эхлээд санаагаа өөрийн үгээр бичээд өгүүлбэрийн бүтцийг шалга. Ойлгомжтой байдал чухал."],
    speaking: ["Take a breath and say your idea in your own words. Pauses are fine; focus on meaning.", "Тайван амьсгаа аваад санаагаа өөрийн үгээр хэл. Түр завсарлахад зүгээр, утгыг чухалчил."],
    vocabulary: ["Choose three words you could use this week and try them in real sentences.", "Энэ долоо хоногт хэрэглэж болох гурван үг сонгоод бодит өгүүлбэр зохио."],
  };
  const fallback: [string, string] = ["Try the task before looking at any examples, then notice one thing you can improve.", "Эхлээд өөрөө оролдоод, дараа нь сайжруулах нэг зүйлээ ол."];
  return <Boro tone="bg-white" title={mn ? "BORO-гийн зөвлөгөө" : "BORO's tip"}>{(tips[skill] ?? fallback)[mn ? 1 : 0]}</Boro>;
}

/** What BORO says once the answers are checked. Written and spoken answers are not marked right or wrong, so he stays quiet about those. */
export function BoroReaction({ result, lang }: { result: ExerciseResult; lang: string }) {
  const mn = lang === "mn";
  const missed = result.results.filter((r) => r.is_correct === false).length;
  if (!result.total_objective) return null;
  if (missed > 0) {
    return (
      <Boro live tone="bg-coral-100" title={mn ? `${missed} хариулт буруу байна` : `${missed} ${missed === 1 ? "answer is" : "answers are"} wrong`}>
        {mn ? "Нэг алдаагаа сонгож тайлбарыг унш. Бататгах дасгал байвал дахин оролдохын өмнө хий."
          : "Pick one mistake and read its explanation. If a quick practice question is available, try it before doing the exercise again."}
      </Boro>
    );
  }
  return (
    <Boro live happy tone="bg-ice-200" title={mn ? "Бүгд зөв. BORO хүртэл инээлээ." : "All correct. Even BORO is laughing."}>
      {mn ? "Дараагийн хичээлээс өмнө хэрэгтэй нэг хэллэгээ харалгүй санахыг оролд." : "Before your next lesson, recall one useful phrase without looking back."}
    </Boro>
  );
}
