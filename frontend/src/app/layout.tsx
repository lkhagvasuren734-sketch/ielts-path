import type { Metadata, Viewport } from "next";
import "./globals.css";
import { I18nProvider } from "@/lib/i18n";

export const metadata: Metadata = {
  title: { default: "IELTS Path — Adaptive English & IELTS preparation", template: "%s · IELTS Path" },
  description: "Build real English skills first, then prepare for IELTS. Personalised learning paths in English and Mongolian.",
};

export const viewport: Viewport = { themeColor: "#1b2d54", width: "device-width", initialScale: 1 };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="mn">
      <body>
        <I18nProvider>{children}</I18nProvider>
      </body>
    </html>
  );
}
