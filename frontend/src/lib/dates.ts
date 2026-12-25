import type { Lang } from "./types";

const DAYS_MN = ["Ня", "Да", "Мя", "Лх", "Пү", "Ба", "Бя"];
const two = (n: number) => String(n).padStart(2, "0");

/** Dates in the student's language. Browsers often have no Mongolian date names and show English ones, so Mongolian is written here. */
export function formatDate(d: string | Date, lang: Lang, opts: { year?: boolean; weekday?: boolean; time?: boolean } = {}) {
  const x = typeof d === "string" ? new Date(d.length === 10 ? `${d}T00:00:00` : d) : d;
  const { year = true, weekday = false, time = false } = opts;
  const clock = time ? `, ${two(x.getHours())}:${two(x.getMinutes())}` : "";
  if (lang === "mn") return `${weekday ? `${DAYS_MN[x.getDay()]}, ` : ""}${year ? `${x.getFullYear()} оны ` : ""}${x.getMonth() + 1}-р сарын ${x.getDate()}${clock}`;
  return x.toLocaleDateString("en-GB", { day: "numeric", month: "short", ...(year && { year: "numeric" }), ...(weekday && { weekday: "short" }) }) + clock;
}

export function weekdayShort(d: string, lang: Lang) {
  const x = new Date(`${d}T00:00:00`);
  return lang === "mn" ? DAYS_MN[x.getDay()] : x.toLocaleDateString("en-GB", { weekday: "short" });
}
