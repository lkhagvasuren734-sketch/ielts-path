export type Lang = "mn" | "en";
export type CEFR = "A0" | "A1" | "A2" | "B1" | "B2" | "C1" | "C2";
export type Skill = "grammar" | "vocabulary" | "reading" | "writing" | "listening" | "speaking";
export type ProgressStatus = "not_started" | "in_progress" | "completed";

export interface Profile {
  self_reported_level: CEFR | null;
  current_level: CEFR | null;
  target_band: string | null;
  target_exam_date: string | null;
  daily_study_minutes: number;
  main_objective: string | null;
  entry_path: "foundation" | "assessment" | null;
  placement_required: boolean;
  placement_completed_at: string | null;
  onboarding_completed: boolean;
  timezone: string;
  reminder_time: string | null;
  age?: number | null;
  referral_source?: string | null;
  target_level?: string | null;
}

export interface Access {
  state: "admin" | "subscribed" | "trial" | "expired";
  has_premium: boolean;
  trial_ends_at: string | null;
  trial_seconds_left: number;
  subscription_expires_at: string | null;
  scopes?: string[];
}

export interface Me {
  user: { id: string; email: string; full_name: string; role: "student" | "admin"; preferred_language: Lang;
          email_verified: boolean; trial_started_at: string | null; trial_ends_at: string | null; created_at: string };
  profile: Profile | null;
  access: Access;
  has_password: boolean;
  has_google: boolean;
  email_enabled?: boolean;
  english_only?: boolean;
}

export interface LessonSummary {
  id: string; slug: string; title: string; title_mn: string | null; lesson_type: string; skill: Skill;
  order_index: number; estimated_minutes: number; is_premium: boolean; status: ProgressStatus;
  best_score: string | null; locked: boolean; lock_reason: string | null;
}

export interface ModuleOut {
  id: string; slug: string; title: string; title_mn: string | null; description: string | null;
  description_mn: string | null; grammar_topic: string | null; order_index: number; lessons: LessonSummary[];
  completed_lessons: number;
}

export interface CourseSummary {
  id: string; slug: string; title: string; title_mn: string | null; description: string | null;
  description_mn: string | null; track: "general_english" | "ielts_academic"; cefr_level: CEFR; order_index: number;
  module_count: number; lesson_count: number; completed_lessons: number; level_locked: boolean; subscription_locked?: boolean; estimated_minutes: number;
}

export interface CourseDetail extends CourseSummary { modules: ModuleOut[] }

export interface ContentBlock {
  id: string; block_type: string; order_index: number; heading: string | null; body_en: string | null;
  body_mn: string | null; media_url: string | null; transcript: string | null; data: Record<string, unknown> | null;
}

export interface QuestionPublic {
  id: string; order_index: number; question_type: string; prompt: string; prompt_mn: string | null;
  options: { key: string; text: string }[] | null; points: number; min_words: number | null;
}

export interface ExercisePublic {
  id: string; title: string; instructions_en: string | null; instructions_mn: string | null; exercise_type: string;
  skill: Skill; order_index: number; audio_url: string | null; passage: string | null; max_plays: number | null;
  has_audio_transcript: boolean; has_audio_file?: boolean; speed_choice?: boolean; data: Record<string, unknown> | null; questions: QuestionPublic[];
}

export interface LessonDetail {
  id: string; slug: string; title: string; title_mn: string | null; summary: string | null; summary_mn: string | null;
  lesson_type: string; skill: Skill; estimated_minutes: number; pass_score: number; module_id: string;
  module_title: string; module_title_mn?: string | null; course_slug: string; content_blocks: ContentBlock[]; exercises: ExercisePublic[];
  status: ProgressStatus; best_score: string | null; previous_lesson_id: string | null; next_lesson_id: string | null;
}

export interface QuestionResult {
  question_id: string; is_correct: boolean | null; your_answer: string | null; correct_answer: string | null;
  explanation_en: string | null; explanation_mn: string | null; submission_id: string | null; feedback_status: string | null;
  feedback?: AnswerFeedback | null;
}
export interface Bilingual { kind?: string; en: string; mn: string | null }
/** A note on the student's own text (backend: services/text_notes.py). */
export interface TextNote extends Bilingual { kind: string; tone: "fix" | "good" | "tip"; quote: string | null; better: string | null; count: number; again?: boolean }
export interface RepeatedMistake { tag: string; count: number; title: string; title_mn: string | null; lesson_id: string | null }
export interface AnswerFeedback {
  mistake_en: string; mistake_mn: string | null; diagnosis?: Bilingual | null; explanation_en: string | null; explanation_mn: string | null; rule_heading: string | null;
  example: { en: string; mn: string | null } | null;
  practice: { question_id: string; prompt: string; question_type: string; options: { key: string; text: string }[] | null } | null;
}

export interface ExerciseResult {
  exercise_id: string; correct: number; total_objective: number; score: string | null; results: QuestionResult[];
  lesson_status: ProgressStatus; lesson_score: string | null; lesson_completed_now: boolean; level_up?: string | null; exam_result_id?: string | null;
  needs_extra_practice: boolean; next_lesson_id: string | null; focus?: Bilingual | null; improvement?: Bilingual | null;
}

export interface ExamSection { score: number; correct?: number; total?: number; words?: number; min_words?: number | null; flags?: string[]; weight?: number; passed: boolean; strong: boolean }
export interface ExamPlanItem {
  key: string; week: number; lesson_id: string; title: string; title_mn: string; skill: Skill; minutes: number;
  reason_en: string; reason_mn: string; link: string; retake?: boolean; completed: boolean;
}
export interface ExamResultSummary {
  id: string; level: string; overall: number; passed: boolean; created_at: string; lesson_id: string;
  sections: Partial<Record<"grammar" | "reading" | "listening" | "writing" | "speaking", ExamSection>>;
}
export interface ExamResult extends ExamResultSummary {
  weak_topics: { tag: string; missed: number; total: number; module_id: string | null; title: string; title_mn: string }[];
  pass_rule: { overall: number; section_min: number | null; productive_min?: number | null; weights?: Record<string, number | null> };
  plan: {
    kind: "retake" | "next_level"; level: string; next_level: string | null; daily_minutes: number; weeks: number; total_minutes: number;
    review?: { question_id: string; skill: "grammar" | "reading"; prompt: string; given: string; correct: string; explanation_en: string; explanation_mn?: string | null }[];
    summary_en: string; summary_mn: string; form_b?: { score: number; objective: number | null; speaking: number | null; status: "confirmed" | "needs_review"; min: number }; items: ExamPlanItem[]; completed_items: number; item_count: number;
  };
}
