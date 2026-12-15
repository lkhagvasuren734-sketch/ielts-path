"use client";

import { SkillLessons } from "@/components/SkillLessons";

export default function Page() {
  return <SkillLessons skill="speaking" intro={{ en: "Pronunciation, conversations and IELTS Speaking Parts 1–3.", mn: "Дуудлага, харилцан яриа, IELTS Speaking 1–3-р хэсэг." }}
    introBasic={{ en: "Pronunciation and speaking practice for your level: simple questions and everyday conversations.", mn: "Таны түвшний дуудлага ба ярианы дасгал: энгийн асуулт, өдөр тутмын яриа." }} />;
}
