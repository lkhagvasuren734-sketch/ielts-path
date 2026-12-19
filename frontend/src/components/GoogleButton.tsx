"use client";

import Script from "next/script";
import { useEffect, useRef, useState } from "react";
import { api } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

function GoogleLabel() {
  const { t } = useI18n();
  return <span>{t("auth.google")}</span>;
}

type GoogleId = {
  accounts: { id: {
    initialize: (o: { client_id: string; callback: (r: { credential: string }) => void }) => void;
    renderButton: (el: HTMLElement, o: Record<string, unknown>) => void;
  } };
};

/** Google Identity Services button. The ID token is verified server-side by the API. */
export function GoogleButton({ onDone, onError }: { onDone: () => void; onError: (msg: string) => void }) {
  const clientId = process.env.NEXT_PUBLIC_GOOGLE_CLIENT_ID;
  const ref = useRef<HTMLDivElement>(null);
  const [ready, setReady] = useState(false);

  useEffect(() => {
    const g = (window as unknown as { google?: GoogleId }).google;
    if (!ready || !clientId || !g || !ref.current) return;
    g.accounts.id.initialize({
      client_id: clientId,
      callback: async ({ credential }) => {
        try {
          await api.auth("google", { id_token: credential });
          onDone();
        } catch (e) {
          onError(e instanceof Error ? e.message : "Google sign-in failed");
        }
      },
    });
    g.accounts.id.renderButton(ref.current, { theme: "outline", size: "large", width: Math.min(400, Math.max(200, Math.round(ref.current.getBoundingClientRect().width))), shape: "rectangular" });
  }, [ready, clientId, onDone, onError]);

  if (!clientId) return null; // hidden until GOOGLE client ID is configured
  return (
    <>
      <Script src="https://accounts.google.com/gsi/client" strategy="afterInteractive" onLoad={() => setReady(true)} />
      {/* Our own look; Google's real (invisible) button sits on top so the click goes through Google's sign-in. */}
      <div className="relative h-12 w-full overflow-hidden rounded-xl">
        <div aria-hidden className="pointer-events-none absolute inset-0 flex items-center justify-center gap-3 rounded-xl border border-slate-300 bg-white text-sm font-semibold text-slate-800">
          <svg width="20" height="20" viewBox="0 0 48 48" aria-hidden>
            <path fill="#EA4335" d="M24 9.5c3.5 0 6.6 1.2 9.1 3.6l6.8-6.8C35.8 2.4 30.3 0 24 0 14.6 0 6.5 5.4 2.6 13.2l7.9 6.1C12.4 13.6 17.7 9.5 24 9.5z" />
            <path fill="#4285F4" d="M46.5 24.5c0-1.6-.1-3.1-.4-4.5H24v9h12.7c-.6 3-2.3 5.5-4.8 7.2l7.5 5.8c4.4-4.1 7.1-10.1 7.1-17.5z" />
            <path fill="#FBBC05" d="M10.5 28.7c-.5-1.5-.8-3.1-.8-4.7s.3-3.2.8-4.7l-7.9-6.1C.9 16.4 0 20.1 0 24s.9 7.6 2.6 10.8l7.9-6.1z" />
            <path fill="#34A853" d="M24 48c6.5 0 11.9-2.1 15.9-5.8l-7.5-5.8c-2.1 1.4-4.9 2.3-8.4 2.3-6.3 0-11.6-4.1-13.5-9.8l-7.9 6.1C6.5 42.6 14.6 48 24 48z" />
          </svg>
          <GoogleLabel />
        </div>
        <div ref={ref} className="absolute inset-0 flex justify-center opacity-[0.01]" />
      </div>
    </>
  );
}
