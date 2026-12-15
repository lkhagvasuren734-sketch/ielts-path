"use client";

import { useEffect, useState } from "react";
import { PageHeader } from "@/components/ui";
import { useMn } from "@/components/admin/common";
import Overview from "@/components/admin/Overview";
import Users from "@/components/admin/Users";
import Content, { Vocabulary } from "@/components/admin/Content";
import { BankSettingsForm, TransferQueue } from "@/components/admin/Payments";
import IeltsAudio from "@/components/admin/Audio";
import Feedback from "@/components/admin/Feedback";
import { Announcements, AuditLog, PlatformSettings } from "@/components/admin/Settings";

const TABS = [
  ["overview", "Тойм", "Overview"], ["users", "Хэрэглэгчид", "Users"], ["payments", "Төлбөр", "Payments"],
  ["content", "Хичээл", "Lessons"], ["vocabulary", "Үгсийн сан", "Vocabulary"], ["settings", "Тохиргоо", "Settings"],
  ["audio", "IELTS аудио", "IELTS audio"], ["feedback", "Санал хүсэлт", "Feedback"], ["announcements", "Зарлал", "Announcements"], ["audit", "Бүртгэл", "Activity log"],
] as const;
type Tab = (typeof TABS)[number][0];

export default function AdminPage() {
  const { mn, t } = useMn();
  const [tab, setTab] = useState<Tab>("overview");
  useEffect(() => {
    const read = () => { const h = window.location.hash.slice(1); if (TABS.some(([k]) => k === h)) setTab(h as Tab); };
    read();
    window.addEventListener("hashchange", read);
    return () => window.removeEventListener("hashchange", read);
  }, []);
  const go = (k: Tab) => { setTab(k); history.replaceState(null, "", `#${k}`); };

  return (
    <div>
      <PageHeader title={t("Админ", "Admin")} subtitle={t("Сурагч, төлбөр, хичээл, тохиргоог удирдах", "Manage students, payments, lessons and settings")} />
      <nav className="-mx-1 mb-6 flex gap-1 overflow-x-auto pb-1" role="tablist" aria-label={t("Админ хэсгүүд", "Admin sections")}>
        {TABS.map(([k, m, e]) => (
          <button key={k} role="tab" aria-selected={tab === k} onClick={() => go(k)}
            className={`shrink-0 rounded-lg px-3 py-2 text-sm font-medium ${tab === k ? "bg-navy-900 text-white" : "text-slate-700 hover:bg-slate-100"}`}>{mn ? m : e}</button>
        ))}
      </nav>
      <div role="tabpanel">
        {tab === "overview" && <Overview onOpenPayments={() => go("payments")} />}
        {tab === "users" && <Users />}
        {tab === "payments" && <div className="space-y-6"><TransferQueue /><BankSettingsForm /></div>}
        {tab === "content" && <Content />}
        {tab === "vocabulary" && <Vocabulary />}
        {tab === "settings" && <PlatformSettings />}
        {tab === "audio" && <IeltsAudio />}
        {tab === "feedback" && <Feedback />}
        {tab === "announcements" && <Announcements />}
        {tab === "audit" && <AuditLog />}
      </div>
    </div>
  );
}
