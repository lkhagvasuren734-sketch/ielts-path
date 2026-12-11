"""Practice IELTS tests. All passages, recordings scripts, questions and prompts are written for this platform in the
official IELTS format. They are NOT taken from any published test book. Listening scripts are read aloud by the browser's
speech synthesis until studio recordings are added."""

TFNG = [{"key": "true", "text": "True"}, {"key": "false", "text": "False"}, {"key": "not given", "text": "Not Given"}]
YNNG = [{"key": "yes", "text": "Yes"}, {"key": "no", "text": "No"}, {"key": "not given", "text": "Not Given"}]


def gap(n, prompt, accepted, ex="", ex_mn=""):
    return {"n": n, "type": "gap_fill", "prompt": prompt, "answer": {"accepted": accepted}, "explanation": ex, "explanation_mn": ex_mn}


def short(n, prompt, accepted, ex="", ex_mn=""):
    return {"n": n, "type": "short", "prompt": prompt, "answer": {"accepted": accepted}, "explanation": ex, "explanation_mn": ex_mn}


def mcq(n, prompt, options, key, ex="", ex_mn=""):
    return {"n": n, "type": "mcq", "prompt": prompt, "options": [{"key": k, "text": t} for k, t in options], "answer": {"key": key},
            "explanation": ex, "explanation_mn": ex_mn}


def tfng(n, prompt, key, ex="", ex_mn=""):
    return {"n": n, "type": "tfng", "prompt": prompt, "options": TFNG, "answer": {"key": key}, "explanation": ex, "explanation_mn": ex_mn}


def ynng(n, prompt, key, ex="", ex_mn=""):
    return {"n": n, "type": "ynng", "prompt": prompt, "options": YNNG, "answer": {"key": key}, "explanation": ex, "explanation_mn": ex_mn}


def abc(*texts):
    return [(k, t) for k, t in zip("ABC", texts)]


L1_P1 = """Receptionist: Good afternoon, Harbour Fitness Centre.
Caller: Hello, I'd like to ask about joining.
Receptionist: Of course. Can I take your name, please?
Caller: Yes, it's Marcus Bell. That's B, E, L, L.
Receptionist: Thank you, Mr Bell. We have two kinds of membership. The standard one is thirty-five pounds a month and includes the gym and the swimming pool. The premium one costs fifty-five pounds and also includes fitness classes.
Caller: I'm mostly interested in swimming, so I'll take the standard one. Do I have to pay a joining fee?
Receptionist: There is a one-off fee of twenty pounds, but it's free if you join before the end of March.
Caller: Great. And what time does the pool open on Saturdays?
Receptionist: From eight in the morning until four in the afternoon.
Caller: Perfect. Could I come for a tour on Thursday?
Receptionist: Yes. How about half past six in the evening? Please bring some form of identification, such as a passport."""

L1_P2 = """Guide: Welcome to the Steppe Wildlife Reserve. Before we set off, I'd like to tell you a little about the place. The reserve was created more than thirty years ago, mainly to protect the wild horses that had almost disappeared from this region. Today around three hundred of them live here, and they are the main reason scientists visit us. Although many tourists come too, attracting visitors was never the purpose.
You are welcome to take as many photographs as you like, but please do not feed any of the animals, however friendly they seem. Feeding them changes their natural behaviour and can make them ill.
If you hope to see young horses, the best month to visit is June. The foals are born in late spring, and by June they are strong enough to run with the herd. In April it is still too cold and the mares usually keep out of sight, while in September the foals have grown up and look like the adults.
Today's guided walk lasts two hours, so I recommend that you wear comfortable shoes and carry some water.
Finally, a word about the money you paid for your ticket. Some people think it is spent on roads and car parks, but in fact most of it goes towards training our rangers, who need specialist skills to monitor the herds."""

L2_P1 = """Librarian: University Library, how can I help?
Student: Hi, I'm a new student and I'd like to register as a library member.
Librarian: Certainly. Could I have your name?
Student: Alina Chen. Chen is C, H, E, N.
Librarian: And your student number?
Student: It's two, zero, four, seven, eight.
Librarian: Thank you. Which course are you studying?
Student: Marine Biology.
Librarian: Lovely. As a first-year student you can borrow up to eight books at a time, for three weeks. If a book is returned late, there is a charge of fifty pence per day.
Student: That's fine. Can I collect my library card today?
Librarian: Yes, from the main desk, any time before six o'clock."""

L2_P2 = """Lecturer: Today I'd like to talk about sleep and learning. Many students believe that staying up all night before an exam is a good strategy. Research suggests the opposite. When we sleep, the brain moves information from short-term to long-term memory, so a student who sleeps well usually remembers more than one who studies through the night.
One well-known study followed two groups of students over a month. The first group kept a regular bedtime. The second group went to bed at very different times each night. At the end of the month the regular group scored, on average, ten per cent higher in memory tests.
So what can you do? First, try to go to bed at the same time every evening. Second, avoid screens for at least an hour before sleeping, because the light from phones and tablets makes it harder to fall asleep. Third, if you must study late, take a short nap the next day. A twenty-minute nap can improve concentration without making you feel tired afterwards.
Finally, a word about caffeine. A cup of coffee in the morning is harmless for most people, but drinking it in the late afternoon can affect sleep for up to eight hours."""

R1 = """The return of the beaver

A. For several hundred years beavers were absent from the rivers of Britain. Hunted for their fur and for a substance used in medicine, they were wiped out by the sixteenth century. In recent years, however, they have begun to return, first in carefully monitored trials and later in wild populations that appeared along some English rivers.

B. Beavers are often called "ecosystem engineers" because they change the landscape around them. By cutting down trees and building dams, they create ponds and wetlands. These areas store water during heavy rain, which can reduce the risk of flooding in towns further downstream. A study of one catchment found that the peak flow of water after storms fell by about thirty per cent once a family of beavers had settled there.

C. Wetlands made by beavers also support a great variety of wildlife. Frogs, dragonflies, birds and fish all use the shallow ponds, and researchers have recorded more species near beaver dams than along similar streams without them. Some fish, such as young trout, benefit from the cool, deep pools that the dams produce.

D. Not everyone welcomes the animals, however. Farmers report that beavers can flood fields and block drainage channels, and some landowners lose valuable trees. Conservation organisations argue that these problems can usually be solved with simple measures such as pipes that control the water level, and that compensation schemes should be offered where damage cannot be avoided.

E. The future of the species in Britain now depends largely on government policy. Supporters want beavers to be allowed to spread naturally, while opponents prefer that they remain in fenced areas. Whatever is decided, the experience so far shows that restoring a lost species is rarely simple, and that local communities need to be involved from the start."""

R2 = """Learning in a digital age

A. Ten years ago, a classroom without a computer would have seemed ordinary. Today many schools provide every pupil with a tablet, and teachers use online platforms to set homework and track progress. Supporters say this makes lessons more engaging and allows children to learn at their own pace.

B. Critics, however, point out that technology does not automatically improve results. A large international comparison found no clear link between the amount of computer use in school and students' scores in reading or mathematics. In some countries, pupils who used computers moderately did slightly better than those who never used them, but heavy users did worse.

C. One reason may be distraction. A tablet that can display a lesson can also display games and social media. Teachers describe spending a large part of each class simply making sure that pupils are looking at the right screen. Several schools have therefore introduced "device-free hours", and early reports suggest that concentration improves.

D. Another concern is the quality of what students read online. Surveys show that many teenagers find it hard to tell reliable information from advertising or opinion. Educators now argue that the ability to judge sources should be taught as carefully as spelling or grammar.

E. None of this means that technology has no place in the classroom. Used well, it gives pupils in remote areas access to expert teachers, helps students with disabilities, and lets teachers see at once which topics a class has not understood. The challenge for schools is to decide when a screen helps and when a book or a conversation works better."""

TESTS = [
    dict(slug="listening-practice-1", skill="listening", title="Listening Practice Test 1", title_mn="Сонсгол: дадлагын тест 1", minutes=15, order_index=1,
         description="Two sections, 10 questions: form completion and multiple choice.",
         description_mn="2 хэсэг, 10 асуулт: маягт бөглөх, олон сонголттой асуулт.",
         content={"parts": [
             {"title": "Section 1: Gym membership", "title_mn": "1-р хэсэг: Фитнессийн гишүүнчлэл", "transcript": L1_P1,
              "instructions": "Complete the form. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.",
              "instructions_mn": "Маягтыг бөглөнө үү. Хариулт бүрт ХОЁРООС ИЛҮҮГҮЙ ҮГ ба/эсвэл ТОО бичнэ.",
              "questions": [
                  gap(1, "Surname: ___", ["Bell"], "The caller spells his name B-E-L-L.", "Дуудлага хийгч нэрээ B-E-L-L гэж үсэглэсэн."),
                  gap(2, "Standard membership: £___ a month", ["35", "thirty-five", "thirty five"], "Standard membership is thirty-five pounds a month.", "Стандарт гишүүнчлэл сард 35 фунт."),
                  gap(3, "Joining fee is free if you join before the end of ___", ["March"], "Free if you join before the end of March.", "3-р сарын эцсээс өмнө элсвэл үнэгүй."),
                  gap(4, "Pool opens on Saturdays at ___ a.m.", ["8", "8am", "8 am", "8.00", "8:00", "eight"], "From eight in the morning.", "Өглөөний 8 цагаас."),
                  gap(5, "Tour on Thursday at ___ p.m.", ["6.30", "6:30", "half past six", "18:30", "6.30pm", "6:30pm"], "Half past six in the evening.", "Орой 6:30."),
              ]},
             {"title": "Section 2: Steppe Wildlife Reserve", "title_mn": "2-р хэсэг: Тал нутгийн амьтны нөөц газар", "transcript": L1_P2,
              "instructions": "Choose the correct letter, A, B or C.", "instructions_mn": "Зөв үсгийг (A, B эсвэл C) сонгоно уу.",
              "questions": [
                  mcq(6, "Why was the reserve created?", abc("to protect wild horses", "to attract tourists", "to study the climate"), "A", "It was created mainly to protect wild horses.", "Гол зорилго нь зэрлэг морьдыг хамгаалах байсан."),
                  mcq(7, "Visitors must not", abc("take photographs", "feed the animals", "bring water"), "B", "Photographs are welcome; feeding is not allowed.", "Зураг авч болно, харин тэжээж болохгүй."),
                  mcq(8, "The best month to see foals is", abc("April", "June", "September"), "B", "By June the foals are strong enough to run with the herd.", "6-р сард унагууд сүргийнхээ хамт гүйх хүчтэй болдог."),
                  mcq(9, "The guided walk lasts", abc("one hour", "two hours", "three hours"), "B", "Today's walk lasts two hours.", "Өнөөдрийн явган аялал 2 цаг үргэлжилнэ."),
                  mcq(10, "Most of the ticket money is used for", abc("building roads", "training rangers", "feeding the horses"), "B", "Most of it goes towards training rangers.", "Ихэнх нь жижүүрүүдийг сургахад зарцуулагддаг."),
              ]},
         ]}),
    dict(slug="listening-practice-2", skill="listening", title="Listening Practice Test 2", title_mn="Сонсгол: дадлагын тест 2", minutes=15, order_index=2,
         description="Two sections, 10 questions: form completion, multiple choice and short answers.",
         description_mn="2 хэсэг, 10 асуулт: маягт бөглөх, олон сонголттой, богино хариулт.",
         content={"parts": [
             {"title": "Section 1: Library registration", "title_mn": "1-р хэсэг: Номын сангийн бүртгэл", "transcript": L2_P1,
              "instructions": "Complete the notes. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.",
              "instructions_mn": "Тэмдэглэлийг бөглөнө үү. Хариулт бүрт ХОЁРООС ИЛҮҮГҮЙ ҮГ ба/эсвэл ТОО бичнэ.",
              "questions": [
                  gap(1, "Surname: ___", ["Chen"], "Spelled C-H-E-N.", "C-H-E-N гэж үсэглэсэн."),
                  gap(2, "Student number: ___", ["20478"], "Two, zero, four, seven, eight.", "2-0-4-7-8."),
                  gap(3, "Course: ___ Biology", ["Marine"], "Marine Biology.", "Marine Biology."),
                  gap(4, "Maximum number of books: ___", ["8", "eight"], "Up to eight books at a time.", "Нэг дор 8 ном хүртэл."),
                  gap(5, "Late fee: ___ pence per day", ["50", "fifty"], "Fifty pence per day.", "Өдөрт 50 пенс."),
              ]},
             {"title": "Section 2: Sleep and learning", "title_mn": "2-р хэсэг: Нойр ба суралцахуй", "transcript": L2_P2,
              "instructions": "Questions 6-8: choose the correct letter, A, B or C. Questions 9-10: write NO MORE THAN TWO WORDS.",
              "instructions_mn": "6-8: зөв үсгийг сонго. 9-10: ХОЁРООС ИЛҮҮГҮЙ ҮГ бич.",
              "questions": [
                  mcq(6, "During sleep, the brain", abc("rests completely", "moves information into long-term memory", "forgets recent facts"), "B", "Sleep moves information from short-term to long-term memory.", "Нойрны үеэр мэдээлэл богино хугацааны санах ойгоос урт хугацааны санах ой руу шилждэг."),
                  mcq(7, "In the study, the regular group scored", abc("ten per cent higher", "twenty per cent higher", "the same as the other group"), "A", "On average ten per cent higher.", "Дунджаар 10 хувиар өндөр."),
                  mcq(8, "What does the lecturer advise about screens?", abc("Use them to relax before bed", "Avoid them for an hour before sleep", "Use them only in the morning"), "B", "Avoid screens for at least an hour before sleeping.", "Унтахаас өмнө дор хаяж 1 цаг дэлгэцээс зайлсхий."),
                  short(9, "A short ___ the next day can improve concentration.", ["nap", "a nap"], "A twenty-minute nap.", "20 минутын богино нойр."),
                  short(10, "Caffeine in the late afternoon can affect sleep for up to ___ hours.", ["8", "eight"], "Up to eight hours.", "8 цаг хүртэл."),
              ]},
         ]}),
    dict(slug="reading-practice-1", skill="reading", title="Academic Reading Practice Test 1", title_mn="Академик унших: дадлагын тест 1", minutes=20, order_index=1,
         description="One passage, 10 questions: True/False/Not Given, matching headings, sentence completion.",
         description_mn="1 эх, 10 асуулт: True/False/Not Given, гарчиг тааруулах, өгүүлбэр гүйцээх.",
         content={"parts": [
             {"title": "Passage 1: The return of the beaver", "title_mn": "Эх 1: Минж буцаж ирж байна", "passage": R1,
              "instructions": "Questions 1-5: Do the statements agree with the information in the passage? Choose TRUE, FALSE or NOT GIVEN. Questions 6-8: Choose the best heading for each paragraph. Questions 9-10: Complete the sentences with NO MORE THAN TWO WORDS from the passage.",
              "instructions_mn": "1-5: Өгүүлбэр эхтэй тохирч байна уу? TRUE, FALSE, NOT GIVEN. 6-8: Догол мөр бүрт хамгийн тохиромжтой гарчгийг сонго. 9-10: Эхээс ХОЁРООС ИЛҮҮГҮЙ үгээр өгүүлбэрийг гүйцээ.",
              "questions": [
                  tfng(1, "Beavers disappeared from Britain before the seventeenth century.", "true", "They were wiped out by the sixteenth century.", "16-р зуун гэхэд устсан."),
                  tfng(2, "Beavers were hunted only for their meat.", "false", "They were hunted for fur and for a medicinal substance.", "Үслэг болон эмийн бодисын төлөө агнаж байсан."),
                  tfng(3, "Beaver dams can reduce the risk of flooding downstream.", "true", "Wetlands store water during heavy rain.", "Намагт газар хүчтэй борооны усыг хадгалдаг."),
                  tfng(4, "All farmers have been compensated for damage caused by beavers.", "not given", "Compensation schemes are suggested; the passage does not say they were paid.", "Нөхөн олговрын тухай санал болгосон боловч олгосон эсэх дурдаагүй."),
                  tfng(5, "Beavers are now found on every river in England.", "not given", "Only 'some English rivers' are mentioned.", "Зөвхөн зарим голыг дурдсан."),
                  mcq(6, "Paragraph B", [("A", "Problems for landowners"), ("B", "How beavers change the landscape"), ("C", "A decision about the future")], "B", "The paragraph explains dams, ponds and water storage.", "Хөвөө, цөөрөм, усны нөөцийн тухай."),
                  mcq(7, "Paragraph D", [("A", "Problems for landowners"), ("B", "How beavers change the landscape"), ("C", "A decision about the future")], "A", "Flooded fields and lost trees.", "Үерлэсэн талбай, алдсан мод."),
                  mcq(8, "Paragraph E", [("A", "Problems for landowners"), ("B", "How beavers change the landscape"), ("C", "A decision about the future")], "C", "It discusses government policy and what happens next.", "Засгийн газрын бодлого, цаашдын шийдвэр."),
                  gap(9, "Young trout benefit from the cool, deep ___ created by dams.", ["pools"], "'cool, deep pools that the dams produce'.", "'cool, deep pools' гэж бичсэн."),
                  gap(10, "Simple measures such as ___ can control the water level.", ["pipes"], "'pipes that control the water level'.", "'pipes that control the water level'."),
              ]},
         ]}),
    dict(slug="reading-practice-2", skill="reading", title="Academic Reading Practice Test 2", title_mn="Академик унших: дадлагын тест 2", minutes=20, order_index=2,
         description="One passage, 10 questions: Yes/No/Not Given, matching headings, short answers.",
         description_mn="1 эх, 10 асуулт: Yes/No/Not Given, гарчиг тааруулах, богино хариулт.",
         content={"parts": [
             {"title": "Passage 1: Learning in a digital age", "title_mn": "Эх 1: Дижитал эриний суралцахуй", "passage": R2,
              "instructions": "Questions 1-4: Choose the best heading for each paragraph. Questions 5-8: Do the statements agree with the views of the writer? Choose YES, NO or NOT GIVEN. Questions 9-10: Complete the sentences with ONE WORD from the passage.",
              "instructions_mn": "1-4: Догол мөр бүрт гарчиг сонго. 5-8: Өгүүлбэр зохиогчийн үзэлтэй тохирч байна уу? YES, NO, NOT GIVEN. 9-10: Эхээс НЭГ ҮГЭЭР өгүүлбэрийг гүйцээ.",
              "questions": [
                  mcq(1, "Paragraph B", [("A", "Mixed evidence about results"), ("B", "The problem of distraction"), ("C", "Judging online sources"), ("D", "A rapid change in schools")], "A", "It compares computer use and test scores.", "Компьютерын хэрэглээ болон онооны харьцуулалт."),
                  mcq(2, "Paragraph C", [("A", "Mixed evidence about results"), ("B", "The problem of distraction"), ("C", "Judging online sources"), ("D", "A rapid change in schools")], "B", "Tablets can show games and social media.", "Таблет дээр тоглоом, олон нийтийн сүлжээ харагддаг."),
                  mcq(3, "Paragraph D", [("A", "Mixed evidence about results"), ("B", "The problem of distraction"), ("C", "Judging online sources"), ("D", "A rapid change in schools")], "C", "Teenagers find it hard to tell reliable information from advertising.", "Найдвартай мэдээллийг сурталчилгаанаас ялгахад хүндрэлтэй."),
                  mcq(4, "Paragraph A", [("A", "Mixed evidence about results"), ("B", "The problem of distraction"), ("C", "Judging online sources"), ("D", "A rapid change in schools")], "D", "Computers are now in classrooms that once had none.", "Урьд нь компьютергүй байсан ангид одоо байна."),
                  ynng(5, "Technology always improves students' exam results.", "no", "The writer says it does not automatically improve results.", "Автоматаар сайжруулдаггүй гэж бичсэн."),
                  ynng(6, "Teaching students to judge sources is as important as teaching grammar.", "yes", "Educators argue it should be taught as carefully as spelling or grammar.", "Зөв бичгийн дүрэмтэй адил анхааралтай заах ёстой гэсэн."),
                  ynng(7, "Device-free hours should be introduced in all schools.", "not given", "Only some schools have tried them; the writer gives no recommendation.", "Зарим сургууль туршсан, зохиогч зөвлөөгүй."),
                  ynng(8, "Technology has no useful place in the classroom.", "no", "Paragraph E lists several benefits.", "Е догол мөрд олон ашгийг жагсаасан."),
                  gap(9, "Technology lets teachers see at once which topics a class has not ___.", ["understood"], "'lets teachers see at once which topics a class has not understood'.", "'which topics a class has not understood' гэж бичсэн."),
                  gap(10, "Technology gives pupils in ___ areas access to expert teachers.", ["remote"], "'pupils in remote areas'.", "'pupils in remote areas' гэж бичсэн."),
              ]},
         ]}),
    dict(slug="writing-practice-1", skill="writing", title="Academic Writing Practice Test 1", title_mn="Академик бичих: дадлагын тест 1", minutes=60, order_index=1,
         description="Task 1 (table, 150 words) and Task 2 (essay, 250 words).",
         description_mn="Task 1 (хүснэгт, 150 үг), Task 2 (эссэ, 250 үг).",
         content={"parts": [
             {"title": "Task 1", "task": 1, "min_words": 150, "minutes": 20,
              "prompt": "The table shows how students at one university travelled to campus in 2015 and 2025 (% of students). Summarise the information by selecting and reporting the main features, and make comparisons where relevant.",
              "data": "Method      2015   2025\nCar           40     25\nBus           35     30\nBicycle        5     15\nWalking       20     30",
              "hint": "Write 150 words or more. Describe the biggest changes, compare the methods, and do not give your opinion.",
              "hint_mn": "150 ба түүнээс дээш үг бич. Хамгийн их өөрчлөлт, харьцуулалтыг тайлбарла, санал бүү бич."},
             {"title": "Task 2", "task": 2, "min_words": 250, "minutes": 40,
              "prompt": "Some people believe that university education should be free for everyone. Others think students should pay for it. Discuss both views and give your own opinion.",
              "hint": "Write 250 words or more. Introduce the topic, discuss both views, give your opinion, and end with a conclusion.",
              "hint_mn": "250 ба түүнээс дээш үг бич. Удиртгал, хоёр байр суурь, өөрийн санал, дүгнэлт оруул."},
         ]}),
    dict(slug="writing-practice-2", skill="writing", title="Academic Writing Practice Test 2", title_mn="Академик бичих: дадлагын тест 2", minutes=60, order_index=2,
         description="Task 1 (table, 150 words) and Task 2 (problem and solution essay, 250 words).",
         description_mn="Task 1 (хүснэгт, 150 үг), Task 2 (асуудал ба шийдэл эссэ, 250 үг).",
         content={"parts": [
             {"title": "Task 1", "task": 1, "min_words": 150, "minutes": 20,
              "prompt": "The table shows the percentage of households in three countries that owned certain devices in 2010 and 2020. Summarise the information by selecting and reporting the main features, and make comparisons where relevant.",
              "data": "Country   Device         2010   2020\nA         Smartphone       20     90\nA         Computer         60     70\nB         Smartphone       10     75\nB         Computer         35     55\nC         Smartphone       30     95\nC         Computer         70     65",
              "hint": "Write 150 words or more. Choose the key trends; compare the countries.",
              "hint_mn": "150 ба түүнээс дээш үг бич. Гол чиг хандлагыг сонгож, улсуудыг харьцуул."},
             {"title": "Task 2", "task": 2, "min_words": 250, "minutes": 40,
              "prompt": "Air pollution in many cities is getting worse. What are the main causes, and what can governments and individuals do about it?",
              "hint": "Write 250 words or more. Give causes and solutions with examples.",
              "hint_mn": "250 ба түүнээс дээш үг бич. Шалтгаан, шийдлийг жишээтэй тайлбарла."},
         ]}),
    dict(slug="writing-task2-practice-3", skill="writing", title="Academic Writing Task 2 Practice", title_mn="Академик бичих: Task 2 дадлага", minutes=40, order_index=3,
         description="Task 2 only (opinion essay, 250 words).", description_mn="Зөвхөн Task 2 (санал бичих эссэ, 250 үг).",
         content={"parts": [
             {"title": "Task 2", "task": 2, "min_words": 250, "minutes": 40,
              "prompt": "More and more people work from home. Do the advantages of this trend outweigh the disadvantages?",
              "hint": "Write 250 words or more. State your position clearly and support it with reasons and examples.",
              "hint_mn": "250 ба түүнээс дээш үг бич. Байр сууриа тодорхой хэлж, шалтгаан, жишээгээр батал."},
         ]}),
    dict(slug="speaking-practice-1", skill="speaking", title="Speaking Practice Test 1", title_mn="Ярих: дадлагын тест 1", minutes=14, order_index=1,
         description="Part 1 (interview), Part 2 (long turn) and Part 3 (discussion). Speak out loud, then check the transcript.",
         description_mn="1-р хэсэг (ярилцлага), 2-р хэсэг (урт хариулт), 3-р хэсэг (хэлэлцүүлэг). Чангаар ярьж, бичвэрээ шалга.",
         content={"parts": [
             {"title": "Part 1: Interview", "part": 1, "min_words": 30, "seconds": 45, "prompts": [
                 "Where is your hometown, and what do you like about it?", "Do you prefer to study in the morning or in the evening? Why?",
                 "How often do you use public transport?", "What kind of music do you enjoy?"]},
             {"title": "Part 2: Long turn", "part": 2, "min_words": 120, "seconds": 120, "prompts": [
                 "Describe a person who has influenced you.\nYou should say: who this person is, how you know them, what they did, and explain why they influenced you."]},
             {"title": "Part 3: Discussion", "part": 3, "min_words": 60, "seconds": 90, "prompts": [
                 "Why do some people find it difficult to change their habits?", "Do you think older people can learn new skills as quickly as younger people?",
                 "How might the way people learn change in the future?"]},
         ]}),
    dict(slug="speaking-practice-2", skill="speaking", title="Speaking Practice Test 2", title_mn="Ярих: дадлагын тест 2", minutes=14, order_index=2,
         description="Part 1, Part 2 and Part 3 on travel, places and tourism.", description_mn="Аялал, газар нутаг, жуулчлалын сэдвээр 3 хэсэг.",
         content={"parts": [
             {"title": "Part 1: Interview", "part": 1, "min_words": 30, "seconds": 45, "prompts": [
                 "Do you like travelling? Why or why not?", "What do you usually do at the weekend?",
                 "Is there a place in your country that you would recommend to visitors?", "How do you usually keep in touch with friends?"]},
             {"title": "Part 2: Long turn", "part": 2, "min_words": 120, "seconds": 120, "prompts": [
                 "Describe a place you visited that you really enjoyed.\nYou should say: where it was, when you went, what you did there, and explain why you enjoyed it."]},
             {"title": "Part 3: Discussion", "part": 3, "min_words": 60, "seconds": 90, "prompts": [
                 "What are the advantages and disadvantages of tourism for a local community?", "Why do some people prefer to travel alone?",
                 "Do you think people will travel more or less in the future? Why?"]},
         ]}),
]
