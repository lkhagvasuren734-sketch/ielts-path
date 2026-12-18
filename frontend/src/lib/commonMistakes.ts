// Typical English mistakes made by Mongolian speakers, with the reason in Mongolian.
// Written for IELTS Path (original examples). Review the Mongolian wording with a teacher before relying on it.
export type Mistake = { wrong: string; right: string; mn: string };
export type MistakeGroup = { id: string; en: string; mn: string; items: Mistake[] };

export const MISTAKE_GROUPS: MistakeGroup[] = [
  {
    id: "verbs", en: "Verbs and tenses", mn: "Үйл үг, цаг",
    items: [
      { wrong: "I am agree.", right: "I agree.", mn: "Agree нь өөрөө үйл үг тул өмнө нь am хэрэглэхгүй." },
      { wrong: "She go to work.", right: "She goes to work.", mn: "He, she, it-ийн дараах үйл үгэнд энгийн одоо цагт -s залгана." },
      { wrong: "He don't like coffee.", right: "He doesn't like coffee.", mn: "He, she, it-тэй үед do биш does хэрэглэнэ." },
      { wrong: "Does she goes to school?", right: "Does she go to school?", mn: "Does, did-ийн дараа үйл үг үндсэн хэлбэрээрээ (go) орно, -s залгахгүй." },
      { wrong: "I didn't went there.", right: "I didn't go there.", mn: "Didn't өнгөрсөн цагийг аль хэдийн илэрхийлсэн тул үйл үг үндсэн хэлбэртээ (go) үлдэнэ." },
      { wrong: "I am go to school every day.", right: "I go to school every day.", mn: "Монголоор «явдаг» гэхэд туслах үйл үг хэрэггүй. Англиар үндсэн үйл үгийн өмнө am/is/are тавихгүй." },
      { wrong: "She can to swim.", right: "She can swim.", mn: "Can, must, should зэрэг модаль үйл үгийн дараа to хэрэглэхгүй." },
      { wrong: "I want that you come.", right: "I want you to come.", mn: "Want-ийн дараа «that + өгүүлбэр» биш «хүн + to + үйл үг» хэрэглэнэ." },
      { wrong: "I enjoy to swim.", right: "I enjoy swimming.", mn: "Enjoy, finish, avoid зэрэг үйл үгийн дараа үйл үг -ing хэлбэрээр орно." },
      { wrong: "I look forward to meet you.", right: "I look forward to meeting you.", mn: "Look forward to-ийн to нь угтвар үг тул түүний дараа -ing хэлбэр орно." },
      { wrong: "I am working here since 2020.", right: "I have worked here since 2020.", mn: "Өнгөрсөнөөс одоог хүртэл үргэлжилж буй үйлдэлд since, for-той Present Perfect (have + V3) хэрэглэнэ." },
      { wrong: "I have seen him yesterday.", right: "I saw him yesterday.", mn: "Yesterday, last year гэх мэт тодорхой өнгөрсөн цагтай бол Past Simple хэрэглэнэ, Present Perfect биш." },
      { wrong: "It depends from the weather.", right: "It depends on the weather.", mn: "Depend нь үйл үг тул is хэрэггүй, угтвар нь on." },
    ],
  },
  {
    id: "nouns", en: "Nouns and articles", mn: "Нэр үг, a/the",
    items: [
      { wrong: "I bought a new furnitures.", right: "I bought some new furniture.", mn: "Furniture нь тоологддоггүй нэр үг тул a, -s хэрэглэхгүй." },
      { wrong: "I need an advice.", right: "I need some advice.", mn: "Advice тоологддоггүй нэр үг. «Нэг зөвлөгөө» гэхдээ a piece of advice гэнэ." },
      { wrong: "He gave me many informations.", right: "He gave me a lot of information.", mn: "Information тоологддоггүй, олон тоо болдоггүй. Many биш a lot of / much хэрэглэнэ." },
      { wrong: "I have a lot of homeworks.", right: "I have a lot of homework.", mn: "Homework тоологддоггүй нэр үг, -s залгахгүй." },
      { wrong: "She is teacher.", right: "She is a teacher.", mn: "Монгол хэлэнд a/an байдаггүй. Англиар ганц тоотой, тоологддог мэргэжлийн нэрийн өмнө a/an заавал хэрэглэнэ." },
      { wrong: "The life is hard.", right: "Life is hard.", mn: "Ерөнхий ойлголтыг хэлэхэд (life, love, music) the хэрэглэхгүй." },
      { wrong: "I have two childs.", right: "I have two children.", mn: "Child-ийн олон тоо дүрмийн бус: children. Man – men, woman – women, person – people гэх мэтийг цээжил." },
      { wrong: "The people is friendly.", right: "The people are friendly.", mn: "People нь олон тооны утгатай тул are хэрэглэнэ." },
    ],
  },
  {
    id: "prepositions", en: "Prepositions", mn: "Угтвар үг",
    items: [
      { wrong: "I arrived to Ulaanbaatar.", right: "I arrived in Ulaanbaatar.", mn: "Хот, улс руу ирэхэд arrive in, жижиг газар (station, hotel)-д arrive at хэрэглэнэ. Arrive to гэж байхгүй." },
      { wrong: "I'm good in English.", right: "I'm good at English.", mn: "Good, bad, excellent-ийн дараа угтвар нь at." },
      { wrong: "She is married with a doctor.", right: "She is married to a doctor.", mn: "Married-ийн дараа to хэрэглэнэ. «-тай» гэсэн Монгол утгаар with гэж орчуулж болохгүй." },
      { wrong: "I listen music.", right: "I listen to music.", mn: "Монголд «хөгжим сонсох» гэхэд угтвар байхгүй ч англиар listen to гэж хэлнэ." },
      { wrong: "We discussed about the problem.", right: "We discussed the problem.", mn: "Discuss нь шууд тусагдахуунтай үйл үг тул about хэрэггүй." },
      { wrong: "I'm interested on music.", right: "I'm interested in music.", mn: "Interested-ийн дараа угтвар нь in." },
      { wrong: "I study on the morning.", right: "I study in the morning.", mn: "Өдрийн хэсэгт in the morning/afternoon/evening, харин at night. On нь өдөр, огноотой (on Monday)." },
      { wrong: "She explained me the rule.", right: "She explained the rule to me.", mn: "Explain, describe, suggest-ийн дараа хүн рүү шууд хэлж болохгүй, to + хүн хэрэглэнэ." },
    ],
  },
  {
    id: "order", en: "Word order and questions", mn: "Үгийн дараалал, асуулт",
    items: [
      { wrong: "Where you are going?", right: "Where are you going?", mn: "Асуулт өгүүлбэрт туслах үйл үг эзэн нэрийн өмнө гарна (are you)." },
      { wrong: "I don't know where is the bank.", right: "I don't know where the bank is.", mn: "Асуултыг өгүүлбэрийн дотор оруулбал энгийн өгүүлбэрийн дараалал буцна: where + эзэн + үйл үг." },
      { wrong: "I very like music.", right: "I like music very much.", mn: "Монголоор «маш дуртай» гэх ч англиар very үйл үгийн өмнө орохгүй. Very much-ийг төгсгөлд тавь." },
      { wrong: "Always I drink tea in the morning.", right: "I always drink tea in the morning.", mn: "Always, never, usually зэрэг давтамжийн үг үндсэн үйл үгийн өмнө (am/is/are-ийн дараа) орно." },
      { wrong: "She is more taller than me.", right: "She is taller than me.", mn: "Богино (нэг үет) тэмдэг нэрэнд -er залгана. -er ба more-ийг хамт хэрэглэхгүй." },
      { wrong: "He is the most tallest boy.", right: "He is the tallest boy.", mn: "Богино тэмдэг нэрэнд -est залгана, most нэмэхгүй." },
    ],
  },
  {
    id: "pronouns", en: "Subjects and pronouns", mn: "Эзэн ба төлөөний үг",
    items: [
      { wrong: "Is raining today.", right: "It is raining today.", mn: "Монгол хэлэнд эзэн нэр орхиж болдог ч англи өгүүлбэрт эзэн заавал байх ёстой (it, there)." },
      { wrong: "There is many people here.", right: "There are many people here.", mn: "There is/are-ийн дараах нэр олон тоотой бол are хэрэглэнэ." },
      { wrong: "He said me about the exam.", right: "He told me about the exam.", mn: "Tell-ийн дараа хүн шууд орно (tell me). Say-ийн дараа хүн хэлэхдээ say to me гэнэ." },
      { wrong: "Me and my friend went home.", right: "My friend and I went home.", mn: "Үйлийг хийсэн эзэн хэсэгт I хэрэглэнэ, me биш. Өөрийгөө хамгийн сүүлд нэрлэх нь эелдэг." },
    ],
  },
  {
    id: "words", en: "Word choice", mn: "Үгийн сонголт",
    items: [
      { wrong: "I did a mistake.", right: "I made a mistake.", mn: "Монголд «хийх» гэдэг нэг үгээр ордог ч англиар make a mistake, do homework, make a decision, do exercise гэх мэт тогтсон хослолоор хэлнэ." },
      { wrong: "Can I make a photo?", right: "Can I take a photo?", mn: "«Зураг авах» нь take a photo. Make a photo гэж хэлэхгүй." },
      { wrong: "Please borrow me your pen.", right: "Please lend me your pen.", mn: "Монголд «зээлэх» хоёр утгатай ч англиар borrow = авах, lend = өгөх. Borrow it from you, lend it to you." },
      { wrong: "I am boring.", right: "I am bored.", mn: "-ed нь хүний мэдрэмж (bored – уйдсан), -ing нь юмны шинж (boring – уйтгартай)." },
      { wrong: "I know him since childhood.", right: "I have known him since childhood.", mn: "Know, like, have зэрэг төлөв заасан үйл үг since/for-той бол Present Perfect-ийг (have known) ашиглана." },
    ],
  },
];
