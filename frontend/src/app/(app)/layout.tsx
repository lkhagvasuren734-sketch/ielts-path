"use client";

import { useEffect, type ReactNode } from "react";
import { usePathname, useRouter } from "next/navigation";
import { AppShell } from "@/components/AppShell";
import { Spinner } from "@/components/ui";
import { MeProvider, useMe } from "@/lib/me";
import { withNext } from "@/lib/next";

function Guard({ children }: { children: ReactNode }) {
  const { me, loading } = useMe();
  const router = useRouter();
  const pathname = usePathname();
  const needsOnboarding = me && me.user.role !== "admin" && !me.profile?.onboarding_completed;
  useEffect(() => {
    if (needsOnboarding && !pathname.startsWith("/profile")) router.replace(pathname === "/membership" ? withNext("/onboarding", pathname + window.location.search) : "/onboarding");
  }, [needsOnboarding, pathname, router]);
  if (loading || !me) return <Spinner />;
  return <AppShell>{children}</AppShell>;
}

export default function AppLayout({ children }: { children: ReactNode }) {
  return (
    <MeProvider>
      <Guard>{children}</Guard>
    </MeProvider>
  );
}
