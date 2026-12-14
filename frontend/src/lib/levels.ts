import type { CEFR } from "./types";

export const LEVELS: { code: CEFR; label: string; en: string; mn: string; descEn: string; descMn: string }[] = [
  { code: "A0", label: "Pre-A1", en: "Absolute beginner", mn: "Огт эхлэгч", descEn: "I am starting from zero: greetings, numbers and very simple words.", descMn: "Би тэгээс эхэлж байна: мэндчилгээ, тоо, маш энгийн үгс." },
  { code: "A1", label: "A1", en: "Beginner", mn: "Анхан шат", descEn: "I know a few words and simple phrases.", descMn: "Цөөн үг, энгийн хэллэг мэднэ." },
  { code: "A2", label: "A2", en: "Elementary", mn: "Анхан дунд", descEn: "I can talk about everyday topics in simple sentences.", descMn: "Өдөр тутмын сэдвээр энгийн өгүүлбэрээр ярьж чадна." },
  { code: "B1", label: "B1", en: "Intermediate", mn: "Дунд", descEn: "I can handle most everyday situations and write simple texts.", descMn: "Ихэнх өдөр тутмын нөхцөлд харилцаж, энгийн эх бичиж чадна." },
  { code: "B2", label: "B2", en: "Upper Intermediate", mn: "Дунд дээд", descEn: "I can discuss many topics and write clear, detailed texts.", descMn: "Олон сэдвээр ярилцаж, тодорхой дэлгэрэнгүй бичиж чадна." },
  { code: "C1", label: "C1", en: "Advanced", mn: "Ахисан", descEn: "I use English fluently for study and work.", descMn: "Сурлага, ажилдаа англи хэлийг чөлөөтэй хэрэглэдэг." },
  { code: "C2", label: "C2", en: "Proficient", mn: "Төгс эзэмшсэн", descEn: "I understand almost everything and express myself precisely.", descMn: "Бараг бүгдийг ойлгож, нарийн илэрхийлж чадна." },
];

export const OBJECTIVES = [
  { code: "ielts_academic", en: "IELTS Academic", mn: "IELTS Академик" },
  { code: "ielts_general", en: "IELTS General Training", mn: "IELTS Ерөнхий" },
  { code: "study_abroad", en: "Study abroad", mn: "Гадаадад суралцах" },
  { code: "work", en: "English for work", mn: "Ажилдаа хэрэглэх" },
  { code: "general_english", en: "Improve general English", mn: "Ерөнхий англи хэлээ сайжруулах" },
  { code: "travel", en: "Travel and daily life", mn: "Аялал, өдөр тутам" },
];

export const levelName = (code: string | null | undefined, lang: "mn" | "en") => {
  const l = LEVELS.find((x) => x.code === code);
  return l ? `${l.label} · ${lang === "mn" ? l.mn : l.en}` : "—";
};

/** Lesson time plus ~50% for vocabulary, mistake review and feedback, studying 6 days a week. */
export function studyWeeks(lessonMinutes: number, dailyMinutes: number) {
  return Math.max(1, Math.ceil((lessonMinutes * 1.5) / (dailyMinutes * 6)));
}
