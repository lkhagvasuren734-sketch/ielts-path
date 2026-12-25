"use client";

import Link from "next/link";
import { use, useEffect, useState } from "react";
import { PhraseCards, type Phrase } from "@/components/PhraseCards";
import { LoadError, MemberGate, Spinner } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

type Topic = { slug: string; title: string; title_mn: string; scene: string; pictures?: number; sentences: Phrase[] };

export default function TopicPage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = use(params);
  const { pick } = useI18n();
  const [topic, setTopic] = useState<Topic | null>(null);
  const [locked, setLocked] = useState(false);
  const [failed, setFailed] = useState(false);
  useEffect(() => { api.get<Topic>(`/phrases/${slug}`).then(setTopic).catch((e) => { if (e instanceof ApiError && e.code === "subscription_required") setLocked(true); else setFailed(true); }); }, [slug]);
  if (locked) return <MemberGate text={pick("The mall and airport topics are free. The other topics are open to members of every level.", "Дэлгүүр (mall) болон онгоцны буудлын сэдэв үнэгүй. Бусад сэдэв аль ч түвшний гишүүн бүрт нээлттэй.")} />;
  if (failed) return <LoadError onRetry={() => window.location.reload()} />;
  if (!topic) return <Spinner />;
  return (
    <div>
      <Link href="/practical" className="text-sm font-medium text-slate-500 hover:text-navy-800">← {pick("Practical English", "Хэрэглээний англи хэл")}</Link>
      <h1 className="mb-1 mt-2 text-2xl font-bold text-navy-900">{topic.title} <span className="text-lg font-medium text-slate-500">· {topic.title_mn}</span></h1>
      <p className="mb-3 hidden text-sm text-slate-500 sm:block">{pick("Tap the middle to hear it again, the right side for the next card, the left side to go back.", "Голд дарвал дахин уншина, баруун талд дарвал дараагийн карт, зүүн талд дарвал өмнөх карт гарна.")}</p>
      <PhraseCards slug={topic.slug} scene={topic.scene} phrases={topic.sentences} pictures={topic.pictures} />
    </div>
  );
}
