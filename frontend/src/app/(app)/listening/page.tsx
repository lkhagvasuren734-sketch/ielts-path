"use client";

import { SkillLessons } from "@/components/SkillLessons";

export default function Page() {
  return <SkillLessons skill="listening" allLevels intro={{ en: "Listening comprehension and IELTS-style listening questions.", mn: "Сонсож ойлгох ба IELTS загварын сонсгол." }}
    introBasic={{ en: "Listening practice for your level: short dialogues and talks with questions.", mn: "Таны түвшний сонсголын дасгал: богино яриа, ярилцлага, асуултууд." }} />;
}
