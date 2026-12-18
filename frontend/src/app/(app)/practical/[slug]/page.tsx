"use client";

import Link from "next/link";
import { use, useEffect, useState } from "react";
import { PhraseCards, type Phrase } from "@/components/PhraseCards";
import { Spinner } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

type Topic = { slug: string; title: string; title_mn: string; scene: string; pictures?: number; sentences: Phrase[] };


function NeedMember({ mn }: { mn: boolean }) {
  return (
    <div className="card mx-auto max-w-lg p-6 text-center">
      <p className="text-lg font-semibold text-navy-900">🔒 {mn ? "Гишүүнчлэл шаардлагатай" : "Membership required"}</p>
      <p className="mt-2 text-sm text-slate-600">{mn ? "Дэлгүүр (mall) болон онгоцны буудлын сэдэв үнэгүй. Бусад сэдэв аль ч түвшний гишүүн бүрт нээлттэй." : "The mall and airport topics are free. The other topics are open to members of every level."}</p>
      <Link href="/membership" className="btn-accent mt-4 inline-block">{mn ? "Багц сонгох" : "Choose a plan"}</Link>
    </div>
  );
}

export default function TopicPage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = use(params);
  const { pick } = useI18n();
  const [topic, setTopic] = useState<Topic | null>(null);
  const [locked, setLocked] = useState(false);
  useEffect(() => { api.get<Topic>(`/phrases/${slug}`).then(setTopic).catch((e) => { if (e instanceof ApiError && e.code === "subscription_required") setLocked(true); }); }, [slug]);
  if (locked) return <NeedMember mn={pick("", "mn") === "mn"} />;
  if (!topic) return <Spinner />;
  return (
    <div>
      <Link href="/practical" className="text-sm font-medium text-slate-500 hover:text-navy-800">← {pick("Practical English", "Хэрэглээний англи хэл")}</Link>
      <h1 className="mb-1 mt-2 text-2xl font-bold text-navy-900">{topic.title} <span className="text-lg font-medium text-slate-500">· {topic.title_mn}</span></h1>
      <p className="mb-3 text-sm text-slate-500">{pick("Tap the middle to hear it again, the right side for the next card, the left side to go back.", "Голд дарвал дахин уншина, баруун талд дарвал дараагийн карт, зүүн талд дарвал өмнөх карт гарна.")}</p>
      <PhraseCards slug={topic.slug} scene={topic.scene} phrases={topic.sentences} pictures={topic.pictures} />
    </div>
  );
}
