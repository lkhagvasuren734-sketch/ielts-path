"use client";

import { SkillLessons } from "@/components/SkillLessons";

export default function Page() {
  return <SkillLessons skill="writing" intro={{ en: "Sentence, paragraph and IELTS-style writing tasks.", mn: "Өгүүлбэр, догол мөр ба IELTS загварын бичих даалгаврууд." }}
    introBasic={{ en: "Writing tasks for your level: sentences, short paragraphs and short texts.", mn: "Таны түвшний бичих даалгаврууд: өгүүлбэр, богино догол мөр, богино бичвэр." }} />;
}
