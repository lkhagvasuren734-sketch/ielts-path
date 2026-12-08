"use client";

import { ReactNode } from "react";
import { ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

export function useMn() {
  const { lang } = useI18n();
  const mn = lang === "mn";
  return { mn, t: (m: string, e: string) => (mn ? m : e) };
}

export function errText(e: unknown, mn: boolean) {
  return e instanceof ApiError ? (mn && e.messageMn ? e.messageMn : e.message) : String(e);
}

export function fmtDate(d: string | null | undefined, mn: boolean, time = false) {
  if (!d) return "—";
  return new Date(d).toLocaleString(mn ? "mn-MN" : "en-GB", time ? { dateStyle: "medium", timeStyle: "short" } : { dateStyle: "medium" });
}

export const mnt = (n: number) => `${n.toLocaleString("en-US")} ₮`;

export function Section({ title, action, children }: { title: string; action?: ReactNode; children: ReactNode }) {
  return (
    <section className="card p-5">
      <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
        <h2 className="text-lg font-semibold text-navy-900">{title}</h2>
        {action}
      </div>
      {children}
    </section>
  );
}

export function Notice({ kind, children }: { kind: "ok" | "error"; children: ReactNode }) {
  return <p role={kind === "error" ? "alert" : "status"} className={`rounded-lg px-3 py-2 text-sm ${kind === "ok" ? "bg-sage-50 text-sage-700" : "bg-red-50 text-red-800"}`}>{children}</p>;
}

export function Badge({ tone, children }: { tone: "green" | "amber" | "slate" | "red" | "navy"; children: ReactNode }) {
  const c = { green: "bg-sage-50 text-sage-700", amber: "bg-amber-50 text-amber-800", slate: "bg-slate-100 text-slate-700",
    red: "bg-red-50 text-red-800", navy: "bg-navy-50 text-navy-700" }[tone];
  return <span className={`inline-flex items-center rounded-full px-2 py-0.5 text-xs font-semibold ${c}`}>{children}</span>;
}

export const ACCESS_LABEL: Record<string, [string, string, "green" | "amber" | "slate" | "navy"]> = {
  subscribed: ["Гишүүн", "Member", "green"],
  trial: ["Туршилт", "Trial", "amber"],
  expired: ["Эрхгүй", "No access", "slate"],
  admin: ["Админ", "Admin", "navy"],
};
