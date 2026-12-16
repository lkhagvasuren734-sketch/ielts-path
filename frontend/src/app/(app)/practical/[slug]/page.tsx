"use client";

import Link from "next/link";
import { use, useEffect, useState } from "react";
import { PhraseCards, type Phrase } from "@/components/PhraseCards";
import { Spinner } from "@/components/ui";
import { api } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

type Topic = { slug: string; title: string; title_mn: string; scene: string; sentences: Phrase[] };

export default function TopicPage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = use(params);
  const { pick } = useI18n();
  const [topic, setTopic] = useState<Topic | null>(null);
  useEffect(() => { api.get<Topic>(`/phrases/${slug}`).then(setTopic); }, [slug]);
  if (!topic) return <Spinner />;
  return (
    <div>
      <Link href="/practical" className="text-sm font-medium text-slate-500 hover:text-navy-800">← {pick("Practical English", "Хэрэглээний англи хэл")}</Link>
      <h1 className="mb-1 mt-2 text-2xl font-bold text-navy-900">{topic.title} <span className="text-lg font-medium text-slate-500">· {topic.title_mn}</span></h1>
      <p className="mb-5 text-sm text-slate-500">{pick("Tap the middle to hear it again, the right side for the next card, the left side to go back.", "Голд дарвал дахин уншина, баруун талд дарвал дараагийн карт, зүүн талд дарвал өмнөх карт гарна.")}</p>
      <PhraseCards scene={topic.scene} phrases={topic.sentences} />
    </div>
  );
}
