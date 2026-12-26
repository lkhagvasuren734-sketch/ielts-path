import type { Metadata, Viewport } from "next";
import { Geologica, Golos_Text } from "next/font/google";
import "./globals.css";
import { I18nProvider } from "@/lib/i18n";

// Next.js downloads both fonts at build time and serves them from this site. cyrillic-ext holds the Mongolian letters Ө and Ү.
const display = Geologica({ subsets: ["latin", "cyrillic", "cyrillic-ext"], variable: "--font-geologica", display: "swap" });
const text = Golos_Text({ subsets: ["latin", "cyrillic", "cyrillic-ext"], variable: "--font-golos", display: "swap" });

export const metadata: Metadata = {
  title: { default: "IELTS Path — Adaptive English & IELTS preparation", template: "%s · IELTS Path" },
  description: "Build real English skills first, then prepare for IELTS. Personalised learning paths in English and Mongolian.",
};

export const viewport: Viewport = { themeColor: "#00367f", width: "device-width", initialScale: 1 };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="mn" className={`${display.variable} ${text.variable}`}>
      <body>
        <I18nProvider>{children}</I18nProvider>
      </body>
    </html>
  );
}
