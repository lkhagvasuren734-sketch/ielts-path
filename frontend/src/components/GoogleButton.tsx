"use client";

import Script from "next/script";
import { useEffect, useRef, useState } from "react";
import { api } from "@/lib/api";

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
    g.accounts.id.renderButton(ref.current, { theme: "outline", size: "large", width: 360, shape: "pill" });
  }, [ready, clientId, onDone, onError]);

  if (!clientId) return null; // hidden until GOOGLE client ID is configured
  return (
    <>
      <Script src="https://accounts.google.com/gsi/client" strategy="afterInteractive" onLoad={() => setReady(true)} />
      <div ref={ref} className="flex justify-center" />
    </>
  );
}
