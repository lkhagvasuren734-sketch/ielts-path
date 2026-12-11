import { LegalPage, type LegalSection } from "@/components/LegalPage";

export const metadata = { title: "Privacy Policy | IELTS Path" };

const S: LegalSection[] = [
  { h: { en: "What we collect", mn: "Бидний цуглуулдаг мэдээлэл" },
    p: [{ en: "Account data: name, email, password (stored only as a one-way hash), and, if you sign in with Google, your Google account identifier. Profile data you give us: age, how you found the site, your goal and target level or score. Learning data: your progress, answers, test and exam results, and the writing or speaking text you submit. Payment data: plan, amount, status and the bank-transfer reference. Technical data: sign-in sessions, device type (user agent) and IP address for security and rate limiting.",
          mn: "Бүртгэлийн мэдээлэл: нэр, имэйл, нууц үг (зөвхөн нэг талын хэш хэлбэрээр), Google-ээр нэвтэрсэн бол Google хаягийн танигч. Таны өгсөн профайл мэдээлэл: нас, сайтыг хаанаас олсон, зорилго, зорилтот түвшин эсвэл оноо. Суралцахуйн мэдээлэл: ахиц, хариулт, тест ба шалгалтын дүн, илгээсэн бичих/ярих текст. Төлбөрийн мэдээлэл: багц, дүн, төлөв, шилжүүлгийн лавлах дугаар. Техникийн мэдээлэл: нэвтрэлтийн сесс, төхөөрөмжийн төрөл (user agent), аюулгүй байдал ба хязгаарлалтад зориулсан IP хаяг." },
         { en: "We do not store card numbers. We do not sell your data.", mn: "Бид картын дугаар хадгалдаггүй. Таны мэдээллийг зардаггүй." }] },
  { h: { en: "Why we use it", mn: "Яагаад ашигладаг вэ" },
    p: [{ en: "To run your account and lessons, track your progress and plan your studies, confirm payments, keep the service secure (for example one device per account), answer your feedback, and send account emails such as email verification and password reset.",
          mn: "Бүртгэл ба хичээлийг ажиллуулах, ахиц хянах, төлөвлөгөө гаргах, төлбөр баталгаажуулах, үйлчилгээний аюулгүй байдлыг хангах (жишээ нь нэг бүртгэл – нэг төхөөрөмж), санал хүсэлтэд хариулах, имэйл баталгаажуулалт ба нууц үг сэргээх зэрэг бүртгэлийн имэйл илгээхэд ашиглана." }] },
  { h: { en: "Who processes it", mn: "Хэн боловсруулдаг вэ" },
    p: [{ en: "Our hosting provider stores the data and our email provider delivers account emails. Google processes sign-in if you use it. AI scoring of writing and speaking is currently switched off; if it is turned on in future, the text you submit would be sent to the AI provider only to produce your feedback, and this policy will be updated first.",
          mn: "Мэдээллийг манай хостинг үйлчилгээ үзүүлэгч хадгалж, имэйл үйлчилгээ үзүүлэгч бүртгэлийн имэйлийг хүргэнэ. Google-ээр нэвтэрвэл Google нэвтрэлтийг боловсруулна. Бичих ба ярихыг AI-аар үнэлэх үйлчилгээ одоогоор унтраалттай; хэрэв ирээдүйд асаавал таны илгээсэн текстийг зөвхөн санал хүсэлт гаргахын тулд AI үйлчилгээ үзүүлэгчид илгээх бөгөөд энэ бодлогыг урьдчилан шинэчилнэ." }] },
  { h: { en: "How long we keep it", mn: "Хэр удаан хадгалах" },
    p: [{ en: "We keep your data while your account exists. Payment records may be kept longer where the law requires. You can ask us to delete your account and data at any time.",
          mn: "Бүртгэл байгаа хугацаанд мэдээллийг хадгална. Хуулиар шаардсан тохиолдолд төлбөрийн бүртгэлийг илүү удаан хадгалж болно. Та хүссэн үедээ бүртгэл болон мэдээллээ устгуулахаар хүсэж болно." }] },
  { h: { en: "Your choices", mn: "Таны эрх" },
    p: [{ en: "You can see and correct your profile in the app, reset your password, and contact us to get a copy of your data or have it deleted. Cookies: we use only the sign-in cookies needed to keep you logged in; they are not used for advertising.",
          mn: "Профайлаа апп дотроос харж засах, нууц үгээ сэргээх, мөн өөрийн мэдээллийн хуулбар авах эсвэл устгуулахаар бидэнтэй холбогдож болно. Күүки: зөвхөн нэвтэрсэн байдлыг хадгалахад шаардлагатай нэвтрэлтийн күүкиг ашигладаг; сурталчилгаанд ашигладаггүй." }] },
  { h: { en: "Security", mn: "Аюулгүй байдал" },
    p: [{ en: "Passwords are hashed, connections use HTTPS and sign-in tokens are kept in protected cookies. No system is perfectly secure, so please use a strong, unique password.",
          mn: "Нууц үгийг хэшлэн хадгалдаг, холболт HTTPS-ээр явагддаг, нэвтрэлтийн токенууд хамгаалагдсан күүкид байдаг. Төгс аюулгүй систем гэж байхгүй тул хүчтэй, давтагдахгүй нууц үг ашиглана уу." }] },
  { h: { en: "Contact", mn: "Холбоо барих" },
    p: [{ en: "Operator: [company name to be filled in]. Contact: [owner email to be filled in].",
          mn: "Үйл ажиллагаа явуулагч: [байгууллагын нэр бөглөнө]. Холбоо барих: [эзний имэйл бөглөнө]." }] },
];

export default function PrivacyPage() {
  return <LegalPage title={{ en: "Privacy Policy", mn: "Нууцлалын бодлого" }} updated="2026-12-11" sections={S} />;
}
