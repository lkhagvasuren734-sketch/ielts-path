"use client";

import { useParams } from "next/navigation";
import { useEffect, useState } from "react";
import { Spinner } from "@/components/ui";
import { api } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

type R = { receipt_number: string; amount_mnt: number; description: string; period_start: string | null; period_end: string | null;
  issued_at: string; provider: string; provider_payment_id: string | null; sandbox: boolean; customer: { name: string; email: string } };

export default function ReceiptPage() {
  const { id } = useParams<{ id: string }>();
  const { lang } = useI18n();
  const mn = lang === "mn";
  const [r, setR] = useState<R | null>(null);
  useEffect(() => { api.get<R>(`/billing/receipts/${id}`).then(setR); }, [id]);
  if (!r) return <Spinner />;
  const d = (x: string | null) => (x ? new Date(x).toLocaleDateString(mn ? "mn-MN" : "en-GB", { dateStyle: "long" }) : "—");
  const rows: [string, string][] = [
    [mn ? "Баримтын дугаар" : "Receipt number", r.receipt_number],
    [mn ? "Огноо" : "Date", d(r.issued_at)],
    [mn ? "Хэрэглэгч" : "Customer", `${r.customer.name} (${r.customer.email})`],
    [mn ? "Үйлчилгээ" : "Service", r.description],
    [mn ? "Хугацаа" : "Period", `${d(r.period_start)} – ${d(r.period_end)}`],
    [mn ? "Төлбөрийн хэрэгсэл" : "Paid with", `${r.provider.toUpperCase()}${r.provider_payment_id ? ` · ${r.provider_payment_id}` : ""}`],
  ];
  return (
    <div className="mx-auto max-w-xl">
      <section className="card p-6 print:shadow-none">
        <div className="flex items-start justify-between">
          <div>
            <p className="text-lg font-bold text-navy-900">IELTS Path</p>
            <p className="text-sm text-slate-500">{mn ? "Төлбөрийн баримт" : "Payment receipt"}</p>
          </div>
          {r.sandbox && <span className="chip bg-amber-soft text-amber-800">{mn ? "Туршилтын төлбөр" : "Sandbox payment"}</span>}
        </div>
        <dl className="mt-6 divide-y divide-slate-100 text-sm">
          {rows.map(([k, v]) => (
            <div key={k} className="flex justify-between gap-4 py-2"><dt className="text-slate-500">{k}</dt><dd className="text-right font-medium text-slate-800">{v}</dd></div>
          ))}
          <div className="flex justify-between py-3 text-base"><dt className="font-semibold">{mn ? "Нийт" : "Total"}</dt><dd className="font-bold text-navy-900">{r.amount_mnt.toLocaleString("en-US")} ₮</dd></div>
        </dl>
        <button className="btn-outline mt-4 print:hidden" onClick={() => window.print()}>{mn ? "Хэвлэх / PDF" : "Print / save as PDF"}</button>
      </section>
    </div>
  );
}
