"use client";

import { useEffect, useState } from "react";
import { Spinner } from "@/components/ui";
import { api } from "@/lib/api";
import { useMe } from "@/lib/me";
import { BoroSettings } from "./Boro";
import { errText, fmtDate, Notice, Section, useMn } from "./common";

type Platform = { trial_enabled: boolean; trial_hours: number; price_mnt: number; duration_days: number };
type Msg = { kind: "ok" | "error"; text: string } | null;

export function PlatformSettings() {
  const { mn, t } = useMn();
  const [s, setS] = useState<Platform | null>(null);
  const [msg, setMsg] = useState<Msg>(null);
  useEffect(() => { api.get<Platform>("/admin/settings").then(setS); }, []);
  if (!s) return <Spinner />;
  async function save(e: React.FormEvent) {
    e.preventDefault();
    try { setS(await api.put<Platform>("/admin/settings", s)); setMsg({ kind: "ok", text: t("Хадгаллаа", "Saved") }); }
    catch (err) { setMsg({ kind: "error", text: errText(err, mn) }); }
  }
  return (
    <>
      <form onSubmit={save}>
        <Section title={t("Гишүүнчлэл ба туршилт", "Membership and trial")}>
          <div className="space-y-4">
            <div className="grid gap-4 sm:grid-cols-2">
              <div><label className="label" htmlFor="du">{t("Хугацаа (хоног)", "Length (days)")}</label>
                <input id="du" type="number" min={1} max={366} className="input" value={s.duration_days} onChange={(e) => setS({ ...s, duration_days: Number(e.target.value) })} /></div>
              <div><label className="label" htmlFor="th">{t("Туршилт (цаг)", "Free trial (hours)")}</label>
                <input id="th" type="number" min={1} max={720} className="input" value={s.trial_hours} onChange={(e) => setS({ ...s, trial_hours: Number(e.target.value) })} /></div>
            </div>
            <label className="flex items-center gap-2 text-sm"><input type="checkbox" checked={s.trial_enabled} onChange={(e) => setS({ ...s, trial_enabled: e.target.checked })} />
              {t("Шинэ хэрэглэгчдэд үнэгүй туршилт өгөх", "Give new users a free trial")}</label>
            <p className="text-xs text-slate-500">{t("Үнийн өөрчлөлт зөвхөн шинэ төлбөрт хамаарна. Аль хэдийн үүссэн нэхэмжлэх анхны дүнгээрээ үлдэнэ. Автомат сунгалт байхгүй.", "Price changes apply to new checkouts only; open invoices keep their amount. Nothing renews automatically.")}</p>
            <div className="flex items-center gap-3"><button className="btn-primary">{t("Хадгалах", "Save")}</button>{msg && <Notice kind={msg.kind}>{msg.text}</Notice>}</div>
          </div>
        </Section>
        <PlanPrices />
      </form>
      <BoroSettings />
      <EmailCheck />
    </>
  );
}

function PlanPrices() {
  const { mn, t } = useMn();
  const [plans, setPlans] = useState<{ code: string; name_mn: string; name_en: string; price_mnt: number }[] | null>(null);
  const [edit, setEdit] = useState<Record<string, number>>({});
  const [msg, setMsg] = useState<Msg>(null);
  useEffect(() => { api.get<typeof plans>("/admin/plans").then(setPlans); }, []);
  if (!plans) return <Spinner />;
  async function save(code: string) {
    try { setPlans(await api.put<NonNullable<typeof plans>>(`/admin/plans/${code}`, { price_mnt: edit[code] })); setMsg({ kind: "ok", text: t("Үнэ хадгаллаа", "Price saved") }); }
    catch (err) { setMsg({ kind: "error", text: errText(err, mn) }); }
  }
  return (
    <div className="mt-6"><Section title={t("Багцын үнэ", "Plan prices")}>
      <div className="space-y-2">
        {plans.map((p) => (
          <div key={p.code} className="flex items-center gap-3">
            <span className="w-56 text-sm font-medium">{mn ? p.name_mn : p.name_en}</span>
            <input aria-label={p.code} type="number" min={1000} step={100} className="input max-w-40" value={edit[p.code] ?? p.price_mnt} onChange={(e) => setEdit({ ...edit, [p.code]: Number(e.target.value) })} />
            <button type="button" className="btn-outline" disabled={edit[p.code] === undefined || edit[p.code] === p.price_mnt} onClick={() => save(p.code)}>{t("Хадгалах", "Save")}</button>
          </div>
        ))}
      </div>
      {msg && <div className="mt-3"><Notice kind={msg.kind}>{msg.text}</Notice></div>}
    </Section></div>
  );
}

type EmailStatus = { enabled: boolean; provider: string | null; sender: string | null; link_base: string; links_ok: boolean };

function EmailCheck() {
  const { mn, t } = useMn();
  const { me } = useMe();
  const [s, setS] = useState<EmailStatus | null>(null);
  const [to, setTo] = useState<string | null>(null);
  const [msg, setMsg] = useState<Msg>(null);
  const [busy, setBusy] = useState(false);
  useEffect(() => { api.get<EmailStatus>("/admin/email").then(setS).catch((err) => setMsg({ kind: "error", text: errText(err, mn) })); }, [mn]);
  const address = to ?? me?.user.email ?? "";
  async function send() {
    setBusy(true);
    setMsg(null);
    try {
      const r = await api.post<{ ok: boolean; error: string | null }>("/admin/email/test", { to: address });
      setMsg(r.ok ? { kind: "ok", text: t("Илгээгдлээ. Имэйлээ (spam хавтсыг оролцуулан) шалгана уу.", "Sent. Check the inbox, and the spam folder.") }
        : { kind: "error", text: t(`Илгээж чадсангүй: ${r.error}`, `Not sent: ${r.error}`) });
    } catch (err) { setMsg({ kind: "error", text: errText(err, mn) }); }
    finally { setBusy(false); }
  }
  return (
    <div className="mt-6"><Section title={t("Имэйл илгээлт", "Email sending")}>
      <div className="space-y-3 text-sm">
        {s && !s.enabled && <Notice kind="error">{t("Имэйл тохируулаагүй байна. Render дээр ielts-path-api → Environment хэсэгт BREVO_API_KEY, BREVO_SENDER_EMAIL-ийг оруулна уу.", "Email is not set up. In Render, open ielts-path-api → Environment and add BREVO_API_KEY and BREVO_SENDER_EMAIL.")}</Notice>}
        {s?.enabled && <p className="text-slate-600">{t("Илгээгч", "Sender")}: <span className="font-medium text-navy-900">{s.sender}</span> ({s.provider === "brevo" ? "Brevo" : "SMTP"})</p>}
        {s && !s.links_ok && <Notice kind="error">{t(`Имэйл доторх холбоос ${s.link_base} руу заасан тул сурагчдад нээгдэхгүй. Render дээр FRONTEND_URL-д сайтын хаягаа оруулна уу.`, `Links in emails point to ${s.link_base}, so students can't open them. Set FRONTEND_URL in Render to your site's address.`)}</Notice>}
        {s?.enabled && (
          <div className="flex flex-wrap items-center gap-3">
            <input aria-label={t("Туршилтын имэйл хүлээн авах хаяг", "Address for the test email")} type="email" className="input max-w-72" value={address} onChange={(e) => setTo(e.target.value)} />
            <button type="button" className="btn-outline" disabled={busy || !address} onClick={send}>{busy ? t("Илгээж байна…", "Sending…") : t("Туршилтын имэйл илгээх", "Send test email")}</button>
          </div>
        )}
        {msg && <Notice kind={msg.kind}>{msg.text}</Notice>}
      </div>
    </Section></div>
  );
}

export function Announcements() {
  const { mn, t } = useMn();
  const empty = { audience: "all", title_mn: "", title_en: "", body_mn: "", body_en: "", link: "" };
  const [f, setF] = useState(empty);
  const [msg, setMsg] = useState<Msg>(null);
  const [busy, setBusy] = useState(false);
  async function send(e: React.FormEvent) {
    e.preventDefault();
    setBusy(true);
    try {
      const r = await api.post<{ recipients: number }>("/admin/announcements", { ...f, body_mn: f.body_mn || null, body_en: f.body_en || null, link: f.link || null });
      setMsg({ kind: "ok", text: t(`${r.recipients} хэрэглэгчид илгээлээ`, `Sent to ${r.recipients} user(s)`) });
      setF(empty);
    } catch (err) { setMsg({ kind: "error", text: errText(err, mn) }); }
    finally { setBusy(false); }
  }
  const field = (k: keyof typeof f) => ({ value: f[k], onChange: (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement>) => setF({ ...f, [k]: e.target.value }) });
  return (
    <form onSubmit={send}>
      <Section title={t("Зарлал илгээх", "Send an announcement")}>
        <div className="space-y-4">
          <p className="text-sm text-slate-600">{t("Сурагчдын мэдэгдэл хэсэгт гарна. Имэйлээр илгээхгүй.", "Appears in students' notifications. It is not emailed.")}</p>
          <div><label className="label" htmlFor="au">{t("Хэнд", "Audience")}</label>
            <select id="au" className="input sm:w-64" {...field("audience")}>
              <option value="all">{t("Бүх сурагч", "All students")}</option>
              <option value="members">{t("Гишүүд", "Members")}</option>
              <option value="trial">{t("Туршилтын хэрэглэгчид", "Trial users")}</option>
              <option value="no_access">{t("Эрхгүй хэрэглэгчид", "Users without access")}</option>
            </select></div>
          <div className="grid gap-4 sm:grid-cols-2">
            <div><label className="label" htmlFor="tm">{t("Гарчиг (монгол)", "Title (Mongolian)")}</label><input id="tm" required minLength={2} maxLength={200} className="input" {...field("title_mn")} /></div>
            <div><label className="label" htmlFor="te">{t("Гарчиг (англи)", "Title (English)")}</label><input id="te" required minLength={2} maxLength={200} className="input" {...field("title_en")} /></div>
            <div><label className="label" htmlFor="bm">{t("Текст (монгол)", "Message (Mongolian)")}</label><textarea id="bm" rows={3} maxLength={2000} className="input" {...field("body_mn")} /></div>
            <div><label className="label" htmlFor="be">{t("Текст (англи)", "Message (English)")}</label><textarea id="be" rows={3} maxLength={2000} className="input" {...field("body_en")} /></div>
          </div>
          <div><label className="label" htmlFor="ln">{t("Холбоос (заавал биш, жишээ нь /learn)", "Link (optional, e.g. /learn)")}</label>
            <input id="ln" className="input sm:w-64" pattern="/[A-Za-z0-9\/_\-?=&#.]*" placeholder="/learn" {...field("link")} /></div>
          <div className="flex items-center gap-3"><button className="btn-primary" disabled={busy}>{t("Илгээх", "Send")}</button>{msg && <Notice kind={msg.kind}>{msg.text}</Notice>}</div>
        </div>
      </Section>
    </form>
  );
}

type Entry = { id: string; admin_email: string; action: string; target_type: string | null; target_id: string | null;
  details: Record<string, unknown> | null; created_at: string };

const ACTIONS: Record<string, [string, string]> = {
  "membership.grant": ["Гишүүнчлэл олгосон", "Granted membership"], "membership.end": ["Гишүүнчлэл зогсоосон", "Ended membership"],
  "user.block": ["Бүртгэл хаасан", "Blocked account"], "user.unblock": ["Хаалт нээсэн", "Unblocked account"],
  "settings.update": ["Тохиргоо өөрчилсөн", "Changed settings"], "announcement.send": ["Зарлал илгээсэн", "Sent announcement"],
  "bank_transfer.confirm": ["Шилжүүлэг баталгаажуулсан", "Confirmed transfer"], "bank_transfer.reject": ["Шилжүүлэг татгалзсан", "Rejected transfer"],
  "boro.update": ["BORO-гийн тохиргоо өөрчилсөн", "Changed BORO settings"],
  "email.test": ["Туршилтын имэйл илгээсэн", "Sent a test email"],
  "bank_settings.update": ["Дансны тохиргоо өөрчилсөн", "Changed bank account"],
  "course.update": ["Курс засварласан", "Edited course"], "module.create": ["Модуль нэмсэн", "Added module"],
  "module.update": ["Модуль засварласан", "Edited module"], "lesson.create": ["Хичээл нэмсэн", "Added lesson"],
  "lesson.update": ["Хичээл засварласан", "Edited lesson"], "lesson.delete": ["Хичээл устгасан", "Deleted lesson"],
  "lesson.blocks": ["Хичээлийн агуулга засварласан", "Edited lesson content"], "exercise.create": ["Дасгал нэмсэн", "Added exercise"],
  "exercise.update": ["Дасгал засварласан", "Edited exercise"], "exercise.delete": ["Дасгал устгасан", "Deleted exercise"],
  "question.create": ["Асуулт нэмсэн", "Added question"], "question.update": ["Асуулт засварласан", "Edited question"],
  "question.delete": ["Асуулт устгасан", "Deleted question"], "vocabulary.create": ["Үг нэмсэн", "Added word"],
  "vocabulary.update": ["Үг засварласан", "Edited word"], "vocabulary.delete": ["Үг устгасан", "Deleted word"],
};

export function AuditLog() {
  const { mn, t } = useMn();
  const [rows, setRows] = useState<Entry[] | null>(null);
  useEffect(() => { api.get<Entry[]>("/admin/audit?limit=200").then(setRows); }, []);
  return (
    <Section title={t("Админ үйлдлийн бүртгэл", "Admin activity log")}>
      <p className="mb-3 text-sm text-slate-600">{t("Админы хийсэн бүх өөрчлөлт энд хадгалагдана. Устгах боломжгүй.", "Every admin change is recorded here and can't be deleted.")}</p>
      {!rows ? <Spinner /> : rows.length === 0 ? <p className="text-sm text-slate-500">{t("Одоогоор алга.", "Nothing yet.")}</p> : (
        <ul className="divide-y divide-slate-100 text-sm">
          {rows.map((r) => {
            const label = ACTIONS[r.action];
            const d = r.details ?? {};
            const note = (d.note ?? d.reason ?? d.title ?? d.title_en ?? d.word ?? d.prompt) as string | undefined;
            return (
              <li key={r.id} className="py-2.5">
                <p><span className="font-medium text-navy-900">{label ? (mn ? label[0] : label[1]) : r.action}</span>
                  {note ? <span className="text-slate-700"> · {String(note).slice(0, 120)}</span> : null}</p>
                <p className="text-xs text-slate-500">{fmtDate(r.created_at, mn, true)} · {r.admin_email}{r.target_type ? ` · ${r.target_type}` : ""}</p>
              </li>
            );
          })}
        </ul>
      )}
    </Section>
  );
}
