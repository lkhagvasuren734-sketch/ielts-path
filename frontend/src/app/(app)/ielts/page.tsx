"use client";

import { useRouter } from "next/navigation";
import { useEffect } from "react";
import { Spinner } from "@/components/ui";

export default function IeltsPage() {
  const router = useRouter();
  useEffect(() => { router.replace("/learning/ielts-academic"); }, [router]);
  return <Spinner />;
}
