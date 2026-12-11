import { LegalPage, type LegalSection } from "@/components/LegalPage";

export const metadata = { title: "Terms of Service | IELTS Path" };

const S: LegalSection[] = [
  { h: { en: "About the service", mn: "Үйлчилгээний тухай" },
    p: [{ en: "IELTS Path is an online platform for learning English and preparing for the IELTS exam. By creating an account you agree to these terms.",
          mn: "IELTS Path нь англи хэл сурах болон IELTS шалгалтанд бэлдэх онлайн платформ юм. Бүртгүүлснээр та эдгээр нөхцөлийг хүлээн зөвшөөрнө." }] },
  { h: { en: "Your account", mn: "Таны бүртгэл" },
    p: [{ en: "You are responsible for keeping your password safe. An account is for one person and can be signed in on one device at a time. Sharing or reselling access is not allowed and the account may be suspended.",
          mn: "Нууц үгээ хамгаалах нь таны хариуцлага. Бүртгэл нэг хүнд зориулагдсан бөгөөд нэг удаад зөвхөн нэг төхөөрөмж дээр нэвтэрч болно. Хандах эрхийг бусдад дамжуулах, зарахыг хориглоно; зөрчвөл бүртгэлийг түр хаах боломжтой." }] },
  { h: { en: "Free trial", mn: "Үнэгүй туршилт" },
    p: [{ en: "New accounts get a limited free trial. When email verification is active, the trial starts after you verify your email. One trial per person; creating several accounts to get more trials is not allowed.",
          mn: "Шинэ бүртгэл хязгаарлагдмал хугацааны үнэгүй туршилт авна. Имэйл баталгаажуулалт идэвхтэй үед туршилт нь имэйлээ баталгаажуулсны дараа эхэлнэ. Нэг хүнд нэг туршилт; олон бүртгэл үүсгэж давхар туршилт авахыг хориглоно." }] },
  { h: { en: "Plans and payment", mn: "Багц ба төлбөр" },
    p: [{ en: "Each level plan gives access for the period shown at checkout (30 days for single levels, 180 days for 6-month plans). Plans never renew automatically. You can pay by QPay (when available) or by bank transfer; access starts once the payment is confirmed. We do not store card details.",
          mn: "Түвшин тус бүрийн багц нь төлбөр хийх үед харуулсан хугацаанд (нэг түвшин 30 хоног, 6 сарын багц 180 хоног) хүчинтэй. Багц автоматаар сунгагдахгүй. QPay (идэвхтэй үед) эсвэл дансаар шилжүүлж төлнө; төлбөр баталгаажсны дараа эрх нээгдэнэ. Картын мэдээллийг бид хадгалдаггүй." },
         { en: "Upgrading to a higher level is charged as the price difference and keeps your current end date. Higher levels open only after you pass the exam of the level before.",
          mn: "Дээд түвшин рүү ахихад үнийн зөрүүг төлж, одоогийн дуусах огноо хэвээр үлдэнэ. Дээд түвшин нь өмнөх түвшний шалгалтыг давсны дараа нээгдэнэ." }] },
  { h: { en: "Refunds", mn: "Төлбөр буцаалт" },
    p: [{ en: "[Refund policy: to be filled in by the site owner before launch.]", mn: "[Төлбөр буцаах нөхцөл: нээхээс өмнө сайтын эзэн бөглөнө.]" }] },
  { h: { en: "Content and fair use", mn: "Агуулга ба зөв хэрэглээ" },
    p: [{ en: "Lessons, tests and other material are for your personal study. Do not copy, publish or resell them. Practice tests are our own and are not official IELTS or Cambridge materials; scores here are an estimate, not an official result.",
          mn: "Хичээл, тест болон бусад материал нь таны хувийн суралцахад зориулагдсан. Хуулбарлах, нийтлэх, зарахыг хориглоно. Дасгалын тестүүд нь манай өөрийн агуулга бөгөөд албан ёсны IELTS эсвэл Cambridge материал биш; эндхийн оноо нь албан ёсны дүн биш, тооцоолол юм." }] },
  { h: { en: "No guarantee of results", mn: "Үр дүнгийн баталгаа" },
    p: [{ en: "We work to make the service accurate and available, but we cannot promise a particular exam score or uninterrupted service.",
          mn: "Бид үйлчилгээг үнэн зөв, тасралтгүй байлгахыг хичээдэг боловч тодорхой шалгалтын оноо авахыг болон тасалдалгүй ажиллахыг амлах боломжгүй." }] },
  { h: { en: "Changes and contact", mn: "Өөрчлөлт ба холбоо барих" },
    p: [{ en: "We may update these terms; the date above shows the latest version. Contact: [owner email to be filled in]. Operator: [company name to be filled in].",
          mn: "Бид энэ нөхцөлийг шинэчилж болох бөгөөд дээрх огноо нь сүүлийн хувилбарыг заана. Холбоо барих: [эзний имэйл бөглөнө]. Үйл ажиллагаа явуулагч: [байгууллагын нэр бөглөнө]." }] },
];

export default function TermsPage() {
  return <LegalPage title={{ en: "Terms of Service", mn: "Үйлчилгээний нөхцөл" }} updated="2026-12-11" sections={S} />;
}
