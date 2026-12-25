"use client";

import { useEffect } from "react";
import { Oops } from "@/components/Oops";
import { useI18n } from "@/lib/i18n";

export default function ErrorPage({ error, reset }: { error: Error; reset: () => void }) {
  const { t } = useI18n();
  useEffect(() => { console.error(error); }, [error]);
  return <Oops title={{ en: "Something went wrong", mn: "Алдаа гарлаа" }}
    text={{ en: "Your finished lessons are saved. Try again, or go back to your lessons.", mn: "Таны дуусгасан хичээлүүд хадгалагдсан. Дахин оролдох эсвэл хичээл рүүгээ буцна уу." }}
    action={<button type="button" className="btn-primary" onClick={reset}>{t("load.retry")}</button>} />;
}
