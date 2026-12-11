"use client";

import Link from "next/link";
import GoalPlanView from "@/components/GoalPlanView";
import { PageHeader } from "@/components/ui";
import { useI18n } from "@/lib/i18n";

export default function GoalPlanPage() {
  const { lang } = useI18n();
  const mn = lang === "mn";
  return (
    <div className="mx-auto max-w-3xl space-y-5">
      <PageHeader title={mn ? "Миний төлөвлөгөө" : "My plan"} subtitle={mn ? "Зорилгодоо хүрэх зам, шаардлагатай хугацаа." : "The route to your goal and how long it takes."}
        action={<Link href="/profile" className="btn-outline">{mn ? "Зорилго өөрчлөх" : "Change goal"}</Link>} />
      <GoalPlanView />
    </div>
  );
}
