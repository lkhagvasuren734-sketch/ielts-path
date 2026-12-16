"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { PhraseScene } from "@/components/PhraseScene";
import { PageHeader, Spinner } from "@/components/ui";
import { api } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

type Topic = { slug: string; title: string; title_mn: string; scene: string; count: number };

export default function PracticalPage() {
  const { pick } = useI18n();
  const [topics, setTopics] = useState<Topic[] | null>(null);
  useEffect(() => { api.get<{ topics: Topic[] }>("/phrases").then((r) => setTopics(r.topics)); }, []);
  if (!topics) return <Spinner />;
  return (
    <div>
      <PageHeader title={pick("Practical English", "Хэрэглээний англи хэл")}
        subtitle={pick("The most useful everyday sentences, one card at a time, with a native-style voice.", "Өдөр тутамд хамгийн их хэрэглэгддэг өгүүлбэрүүд. Карт бүр дээр англи хоолойгоор уншина.")} />
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
        {topics.map((t) => (
          <Link key={t.slug} href={`/practical/${t.slug}`} className="card group overflow-hidden transition hover:shadow-md">
            <div className="relative h-36"><PhraseScene scene={t.scene} className="h-full w-full" /></div>
            <div className="p-4">
              <h3 className="font-semibold text-navy-900">{t.title}</h3>
              <p className="text-sm text-slate-600">{t.title_mn}</p>
              <p className="text-sm text-slate-500">{t.count} {pick("sentences", "өгүүлбэр")}</p>
            </div>
          </Link>
        ))}
      </div>
    </div>
  );
}
