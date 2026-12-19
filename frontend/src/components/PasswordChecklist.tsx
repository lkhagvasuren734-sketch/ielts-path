"use client";

import { useI18n } from "@/lib/i18n";

/** Live checklist of the password rules the server enforces (8+ characters, a letter and a number). */
export function passwordRules(pw: string) {
  return { length: pw.length >= 8, letter: /[A-Za-z]/.test(pw), digit: /\d/.test(pw) };
}

export function PasswordChecklist({ password }: { password: string }) {
  const { lang } = useI18n();
  const mn = lang === "mn";
  const r = passwordRules(password);
  const rows: [boolean, string][] = [
    [r.length, mn ? "Хамгийн багадаа 8 тэмдэгт" : "At least 8 characters"],
    [r.letter, mn ? "Үсэг (a-z эсвэл A-Z)" : "A letter (a-z or A-Z)"],
    [r.digit, mn ? "Тоо (0-9)" : "A number (0-9)"],
  ];
  return (
    <div className="mt-2">
      <p className="text-xs font-semibold text-slate-600">{mn ? "Нууц үг үүсгэх шаардлага:" : "Password requirements:"}</p>
      <ul className="mt-1.5 space-y-1">
        {rows.map(([ok, text]) => (
          <li key={text} className={`flex items-center gap-2 text-sm ${ok ? "text-sage-700" : "text-slate-500"}`}>
            <span aria-hidden className={`flex h-4 w-4 items-center justify-center rounded-full border text-[10px] ${ok ? "border-sage-500 bg-sage-500 text-white" : "border-slate-300"}`}>{ok ? "✓" : ""}</span>
            <span>{text}</span><span className="sr-only">{ok ? (mn ? " биелсэн" : " done") : (mn ? " биелээгүй" : " not yet")}</span>
          </li>
        ))}
      </ul>
    </div>
  );
}
