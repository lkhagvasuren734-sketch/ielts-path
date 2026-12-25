"use client";

import { createContext, useCallback, useContext, useEffect, useState, type ReactNode } from "react";
import { useRouter } from "next/navigation";
import { api, ApiError } from "./api";
import type { Me } from "./types";
import { useI18n } from "./i18n";

type Ctx = { me: Me | null; loading: boolean; failed: boolean; reload: () => Promise<Me | null>; logout: () => Promise<void> };
const MeContext = createContext<Ctx | null>(null);

export function MeProvider({ children }: { children: ReactNode }) {
  const [me, setMe] = useState<Me | null>(null);
  const [loading, setLoading] = useState(true);
  const [failed, setFailed] = useState(false); // the server did not answer (not the same as being signed out)
  const router = useRouter();
  const { setLang, setLocked } = useI18n();

  const reload = useCallback(async () => {
    try {
      const m = await api.get<Me>("/auth/me");
      setMe(m);
      setFailed(false);
      setLocked(!!m.english_only);
      if (!window.localStorage.getItem("ip_lang")) setLang(m.user.preferred_language);
      return m;
    } catch (e) {
      if (e instanceof ApiError && e.status === 401) {
        setMe(null);
        router.replace(`/login?reason=session&next=${encodeURIComponent(window.location.pathname + window.location.search)}`);
      } else setFailed(true);
      return null;
    } finally {
      setLoading(false);
    }
  }, [router, setLang, setLocked]);

  const logout = useCallback(async () => {
    await api.auth("logout").catch(() => undefined);
    setMe(null);
    router.replace("/login");
  }, [router]);

  useEffect(() => { void reload(); }, [reload]);
  return <MeContext.Provider value={{ me, loading, failed, reload, logout }}>{children}</MeContext.Provider>;
}

export function useMe() {
  const c = useContext(MeContext);
  if (!c) throw new Error("useMe outside MeProvider");
  return c;
}
