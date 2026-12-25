"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { PhraseScene } from "@/components/PhraseScene";
import { LoadError, MemberGate, PageHeader, Spinner } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

type Topic = { slug: string; title: string; title_mn: string; scene: string; count: number; locked?: boolean };

export default function PracticalPage() {
  const { pick } = useI18n();
  const [topics, setTopics] = useState<Topic[] | null>(null);
  const [locked, setLocked] = useState(false);
  const [failed, setFailed] = useState(false);
  useEffect(() => { api.get<{ topics: Topic[] }>("/phrases").then((r) => setTopics(r.topics)).catch((e) => { if (e instanceof ApiError && e.code === "subscription_required") setLocked(true); else setFailed(true); }); }, []);
  if (locked) return <MemberGate text={pick("The mall and airport topics are free. The other topics are open to members of every level.", "Дэлгүүр (mall) болон онгоцны буудлын сэдэв үнэгүй. Бусад сэдэв аль ч түвшний гишүүн бүрт нээлттэй.")} />;
  if (failed) return <LoadError onRetry={() => window.location.reload()} />;
  if (!topics) return <Spinner />;
  return (
    <div>
      <PageHeader title={pick("Practical English", "Хэрэглээний англи хэл")}
        subtitle={pick("The most useful everyday sentences, one card at a time, with a native-style voice.", "Өдөр тутамд хамгийн их хэрэглэгддэг өгүүлбэрүүд. Карт бүр дээр англи хоолойгоор уншина.")} />
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
        {topics.map((t) => {
          const inner = (
            <>
              <div className="relative h-36">
                <PhraseScene scene={t.scene} className="h-full w-full" />
                {t.locked && <span className="absolute right-2 top-2 rounded-full bg-white/90 px-2 py-0.5 text-xs font-semibold text-slate-600">🔒 {pick("Opens after payment", "Төлбөр төлж нээгдэнэ")}</span>}
                {!t.locked && <span className="absolute right-2 top-2 rounded-full bg-sage-100 px-2 py-0.5 text-xs font-semibold text-sage-700">{pick("Free", "Үнэгүй")}</span>}
              </div>
              <div className="p-4">
                <h3 className="font-semibold text-navy-900">{t.title}</h3>
                <p className="text-sm text-slate-600">{t.title_mn}</p>
                <p className="text-sm text-slate-500">{t.count} {pick("sentences", "өгүүлбэр")}</p>
              </div>
            </>
          );
          return t.locked
            ? <Link key={t.slug} href="/membership" className="card group overflow-hidden opacity-70 grayscale transition hover:opacity-90">{inner}</Link>
            : <Link key={t.slug} href={`/practical/${t.slug}`} className="card group overflow-hidden transition hover:shadow-md">{inner}</Link>;
        })}
      </div>
    </div>
  );
}
