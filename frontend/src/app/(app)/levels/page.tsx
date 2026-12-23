"use client";

import Link from "next/link";
import { PageHeader } from "@/components/ui";
import { useI18n } from "@/lib/i18n";
import { useMe } from "@/lib/me";

const L = [
  { code: "A0", label: "Pre-A1", name: "Absolute beginner", nameMn: "Эхлэгч", color: "bg-rose-500", ielts: "—",
    en: ["Greet people and say goodbye", "Say your name, age and country", "Use numbers and ask the price of things", "Understand very short, slow and simple sentences"],
    mn: ["Мэндэлж, баяртай гэж хэлнэ", "Нэр, нас, улсаа хэлнэ", "Тоо хэрэглэж, эд зүйлийн үнийг асууна", "Маш богино, удаан, энгийн өгүүлбэрийг ойлгоно"] },
  { code: "A1", name: "Breakthrough", nameMn: "Эхлэл", color: "bg-orange-500", ielts: "—",
    en: ["Understand and use very simple everyday phrases", "Introduce yourself and others", "Ask and answer questions about personal details", "Interact in a simple way when the other person speaks slowly"],
    mn: ["Өдөр тутмын маш энгийн хэллэгийг ойлгож, хэрэглэнэ", "Өөрийгөө болон бусдыг танилцуулна", "Хувийн мэдээллийн талаар асууж хариулна", "Хажуугийн хүн удаан ярихад энгийнээр харилцана"] },
  { code: "A2", name: "Waystage", nameMn: "Дунд зам", color: "bg-amber-500", ielts: "—",
    en: ["Understand sentences about things that matter to you right away (family, shopping, work)", "Communicate in simple, routine tasks", "Describe your background and surroundings in simple terms"],
    mn: ["Гэр бүл, худалдан авалт, ажил зэрэг ойр сэдвийн өгүүлбэрийг ойлгоно", "Өдөр тутмын энгийн ажилд харилцана", "Өөрийн өнгөрсөн, хүрээлэн буй орчноо энгийнээр тайлбарлана"] },
  { code: "B1", name: "Threshold", nameMn: "Босго", color: "bg-yellow-500", ielts: "~4.0–5.0",
    en: ["Understand the main points of clear speech on familiar topics", "Deal with most situations when travelling", "Write simple connected text on familiar topics", "Describe experiences, events, dreams and ambitions and briefly give reasons"],
    mn: ["Танил сэдвийн тод яриаг гол санаагаар нь ойлгоно", "Аяллын ихэнх нөхцөлд өөрийгөө бодож хүрнэ", "Танил сэдвээр холбоотой энгийн эх бичнэ", "Туршлага, мөрөөдлөө тайлбарлаж, шалтгаанаа товч хэлнэ"] },
  { code: "B2", name: "Vantage", nameMn: "Давуу байдал", color: "bg-lime-500", ielts: "~5.5–6.5",
    en: ["Understand the main ideas of complex texts on concrete and abstract topics", "Interact with a degree of fluency that makes regular conversation with native speakers possible", "Write clear, detailed text on a wide range of subjects and explain a viewpoint"],
    mn: ["Тодорхой ба хийсвэр сэдвийн нарийн эхийн гол санааг ойлгоно", "Эх хэлтэнтэй байнга ярилцахуйц чөлөөтэй харилцана", "Олон сэдвээр тодорхой, дэлгэрэнгүй бичиж, байр сууриа тайлбарлана"] },
  { code: "C1", name: "Effective operational proficiency", nameMn: "Чадварлаг эзэмшсэн", color: "bg-green-600", ielts: "~7.0–8.0",
    en: ["Understand a wide range of demanding, longer texts and recognise implicit meaning", "Express yourself fluently and spontaneously", "Use language flexibly for social, academic and professional purposes", "Produce clear, well-structured, detailed text on complex subjects"],
    mn: ["Хүнд, урт эхийг ойлгож, далд утгыг таньна", "Чөлөөтэй, аяндаа илэрхийлнэ", "Нийгэм, академик, мэргэжлийн зорилгоор хэлийг уян хатан хэрэглэнэ", "Төвөгтэй сэдвээр тодорхой, бүтэцтэй, дэлгэрэнгүй бичнэ"] },
  { code: "C2", name: "Mastery", nameMn: "Төгс эзэмшил", color: "bg-green-800", ielts: "~8.5–9.0",
    en: ["Understand virtually everything you hear or read with ease", "Summarise information from different spoken and written sources into a coherent presentation", "Express yourself spontaneously, very fluently and precisely, even in complex situations"],
    mn: ["Сонссон, уншсан бараг бүгдийг амархан ойлгоно", "Янз бүрийн эх сурвалжийн мэдээллийг нэгтгэж, уялдаатай танилцуулна", "Төвөгтэй нөхцөлд ч аяндаа, маш чөлөөтэй, нарийн илэрхийлнэ"] },
];

export default function LevelsPage() {
  const { lang } = useI18n();
  const { me } = useMe();
  const mn = lang === "mn";
  const mine = me?.profile?.current_level ?? me?.profile?.self_reported_level ?? null;
  return (
    <div className="mx-auto max-w-4xl space-y-5">
      <PageHeader title={mn ? "Түвшний тайлбар" : "Level guide"}
        subtitle={mn ? "Түвшин бүрт хүрсэнээр юу хийж чаддаг болох вэ. Зорилгоо энд үндэслэн сонго." : "What you can do at each level. Use it to choose your goal."} />
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
        {L.map((l) => (
          <section key={l.code} className={`overflow-hidden rounded-2xl border bg-white ${mine === l.code ? "border-navy-700 ring-2 ring-navy-200" : "border-slate-200"}`}>
            <div className={`${l.color} px-4 py-3 text-white`}>
              <div className="flex items-baseline justify-between"><span className="text-2xl font-bold">{l.label ?? l.code}</span>{mine === l.code && <span className="rounded-full bg-white/25 px-2 py-0.5 text-xs">{mn ? "Таны түвшин" : "You are here"}</span>}</div>
              <div className="text-sm opacity-90">{mn ? l.nameMn : l.name}</div>
            </div>
            <div className="p-4">
              <p className="text-xs font-semibold uppercase text-slate-500">{mn ? "Энэ түвшинд та" : "At this level you can"}</p>
              <ul className="mt-2 list-disc space-y-1.5 pl-4 text-sm text-slate-700">{(mn ? l.mn : l.en).map((x) => <li key={x}>{x}</li>)}</ul>
              {l.ielts !== "—" && <p className="mt-3 text-xs text-slate-500">{mn ? `IELTS-ийн ойролцоо оноо: ${l.ielts}` : `Rough IELTS equivalent: ${l.ielts}`}</p>}
            </div>
          </section>
        ))}
      </div>
      <section className="card p-5 text-sm text-slate-700">
        <h2 className="font-semibold text-navy-900">{mn ? "Түвшин хэрхэн нээгдэх вэ" : "How levels open"}</h2>
        <ul className="mt-2 list-disc space-y-1 pl-5">
          <li>{mn ? "Pre-A1, A1, A2: өөрөө сонгож үзнэ. Бүх гишүүдэд нээлттэй." : "Pre-A1, A1, A2: choose it yourself. Open to every member."}</li>
          <li>{mn ? "B1-C2: өмнөх түвшний шалгалтад тэнцсэнээр дараагийн түвшин нээгдэнэ." : "B1-C2: pass the previous level's exam to open the next level."}</li>
          <li>{mn ? "IELTS: төлбөр төлмөгц нээгдэнэ. Эхлээд B1 түвшнээ дуусгахыг зөвлөж байна." : "IELTS: opens as soon as you pay. We recommend finishing B1 first."}</li>
        </ul>
        <p className="mt-3 text-xs text-slate-500">{mn ? "IELTS-ийн оноо нь ойролцоо жишиг бөгөөд албан ёсны харьцуулалт биш." : "IELTS equivalents are rough guides, not an official conversion."}</p>
        <Link href="/membership" className="btn-outline mt-3 inline-flex">{mn ? "Багцуудыг харах" : "See plans"}</Link>
      </section>
    </div>
  );
}
