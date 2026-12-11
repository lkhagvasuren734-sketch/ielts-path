"use client";

import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { Suspense, useEffect, useRef, useState } from "react";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

function Verify() {
  const { lang } = useI18n();
  const mn = lang === "mn";
  const token = useSearchParams().get("token") ?? "";
  const [state, setState] = useState<"working" | "ok" | "bad">(token ? "working" : "bad");
  const [msg, setMsg] = useState<string | null>(null);
  const ran = useRef(false);

  useEffect(() => {
    if (!token || ran.current) return;
    ran.current = true;
    api.post("/auth/verify-email", { token }).then(() => setState("ok")).catch((err) => {
      setMsg(err instanceof ApiError ? (mn && err.messageMn) || err.message : null);
      setState("bad");
    });
  }, [token, mn]);

  return (
    <div>
      <h1 className="text-3xl font-bold tracking-tight text-navy-900">{mn ? "Имэйл баталгаажуулалт" : "Email verification"}</h1>
      <div className="mt-6 space-y-4">
        {state === "working" && <p className="text-sm text-slate-600">{mn ? "Шалгаж байна…" : "Checking…"}</p>}
        {state === "ok" && (
          <>
            <p role="status" className="rounded-xl bg-sage-50 px-4 py-3 text-sm text-sage-700">{mn ? "Имэйл баталгаажлаа. Үнэгүй туршилт эхэллээ." : "Email verified. Your free trial has started."}</p>
            <Link href="/dashboard" className="btn-primary inline-block px-6 py-3">{mn ? "Суралцаж эхлэх" : "Start learning"}</Link>
          </>
        )}
        {state === "bad" && (
          <>
            <p role="alert" className="rounded-xl bg-red-50 px-4 py-3 text-sm text-red-800">{msg ?? (mn ? "Холбоос буруу эсвэл хугацаа нь дууссан байна." : "This link is invalid or has expired.")}</p>
            <p className="text-sm text-slate-600">{mn ? "Нэвтэрч орсны дараа дээд талын мэдэгдлээс шинэ холбоос авна уу." : "Sign in and request a new link from the banner at the top."}</p>
            <Link href="/login" className="font-semibold text-sage-700 hover:underline">{mn ? "Нэвтрэх" : "Sign in"}</Link>
          </>
        )}
      </div>
    </div>
  );
}

export default function VerifyEmailPage() {
  return <Suspense><Verify /></Suspense>;
}
