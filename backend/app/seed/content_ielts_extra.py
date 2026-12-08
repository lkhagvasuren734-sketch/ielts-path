"""Phase 4 IELTS content: more question types for every module (appended to the existing modules by slug)."""
from app.models.enums import ContentBlockType as B, ExerciseType as E, LessonType as LT, Skill as S
from app.seed.builder import gap, mcq, speaking, writing

EXTRA_LESSONS: dict[str, list[dict]] = {
    "ielts-listening": [
        dict(slug="section-3-academic-discussion", title="Section 3: academic discussion", title_mn="3-р хэсэг: эрдэм шинжилгээний яриа",
             type=LT.listening, skill=S.listening, minutes=15,
             blocks=[(B.tip, "Strategy", "Section 3 is a conversation between students and/or a tutor. Speakers often change their minds, so "
                      "wait for the final decision before you choose. Underline the key words in each question and listen for synonyms.",
                      "3-р хэсэг бол оюутнууд эсвэл багшийн яриа. Ярьж буй хүмүүс санаагаа өөрчлөх нь элбэг тул эцсийн шийдвэрийг сонсоод сонго. "
                      "Асуулт бүрийн түлхүүр үгийг тэмдэглээд ижил утгатай үгсийг анхаар.", None)],
             exercises=[dict(title="Planning a research project", type=E.listening_comprehension, skill=S.listening,
                             instr="Choose the correct letter, A, B or C.", instr_mn="Зөв үсгийг (A, B, C) сонгоно уу.",
                             transcript="Tutor: So, Anna and Tom, have you chosen a topic for your project yet?\n"
                                        "Anna: We were going to look at plastic waste on campus, but lots of groups have done that before.\n"
                                        "Tom: So we've decided to study how students use the library at different times of day.\n"
                                        "Tutor: Good. How will you collect your data?\n"
                                        "Tom: At first we planned an online questionnaire, but the response rates are usually low. "
                                        "So we're going to observe students directly and count them every hour.\n"
                                        "Tutor: That's sensible. And what's your main concern?\n"
                                        "Anna: Honestly, it's time. Observation takes much longer than we expected, so we'll split the shifts.\n"
                                        "Tutor: And when is the report due?\n"
                                        "Tom: The deadline was the 3rd of May, but it's been moved to the 10th.",
                             questions=[mcq("The students' project topic is", ["plastic waste on campus", "library use at different times",
                                                                               "student timetables"], "library use at different times"),
                                        mcq("They will collect data mainly by", ["an online questionnaire", "interviews with librarians",
                                                                                 "direct observation"], "direct observation"),
                                        mcq("Their main concern is", ["the amount of time needed", "the cost of equipment",
                                                                      "getting permission"], "the amount of time needed"),
                                        gap("The report is now due on the ___ of May.", ["10th", "10", "tenth"])])]),
        dict(slug="section-4-lecture-notes", title="Section 4: lecture note completion", title_mn="4-р хэсэг: лекцийн тэмдэглэл бөглөх",
             type=LT.listening, skill=S.listening, minutes=15,
             blocks=[(B.tip, "Strategy", "Section 4 is a lecture with no break in the middle. The notes follow the order of the talk, and "
                      "signposts like 'firstly', 'another factor' and 'to sum up' tell you where you are.",
                      "4-р хэсэг нь завсарлагагүй лекц. Тэмдэглэл лекцийн дарааллаар явна. 'firstly', 'another factor', 'to sum up' зэрэг "
                      "холбоос үгс аль хэсэгт явж байгааг заана.", None)],
             exercises=[dict(title="Urban beekeeping", type=E.listening_comprehension, skill=S.listening,
                             instr="Complete the notes. Write ONE WORD ONLY for each answer.",
                             instr_mn="Тэмдэглэлийг бөглөнө үү. Хариулт бүрт ЗӨВХӨН НЭГ ҮГ бичнэ.",
                             transcript="Lecturer: Today I'd like to talk about beekeeping in cities. Firstly, why has it grown so quickly? "
                                        "The main reason is that city gardens and parks offer a surprising variety of flowers, so urban bees "
                                        "often produce more honey than bees in the countryside, where farms grow a single crop. "
                                        "Another factor is education: many schools now keep hives so that children can learn about pollination. "
                                        "However, there are problems. If too many hives are placed in one area, there isn't enough food, and the "
                                        "bees compete with wild species. Some cities, such as Paris, now limit the number of hives on public roofs. "
                                        "To sum up, urban beekeeping can help, but only with careful planning.",
                             questions=[gap("City gardens offer a wide ___ of flowers.", ["variety", "range"]),
                                        gap("Farms in the countryside often grow a single ___.", ["crop"]),
                                        gap("Schools keep hives to teach children about ___.", ["pollination"]),
                                        gap("Too many hives means there is not enough ___.", ["food"]),
                                        gap("Paris limits the number of hives on public ___.", ["roofs"])])]),
    ],
    "ielts-reading": [
        dict(slug="multiple-choice-and-sentence-completion", title="Multiple choice and sentence completion",
             title_mn="Олон сонголт ба өгүүлбэр гүйцээх", type=LT.reading, skill=S.reading, minutes=20,
             blocks=[(B.tip, "Strategy", "Read the question stem first, then scan the passage for the matching section. Answers come in "
                      "passage order for sentence completion. Copy words exactly from the passage and keep to the word limit.",
                      "Эхлээд асуултыг уншаад, текстээс харгалзах хэсгийг хайж ол. Өгүүлбэр гүйцээх даалгаварт хариултууд текстийн дарааллаар "
                      "гарна. Үгийг текстээс яг хуулж, үгийн хязгаарыг баримтал.", None)],
             exercises=[dict(title="The return of the night train", type=E.reading_comprehension, skill=S.reading,
                             instr="Questions 1–3: choose the correct answer. Questions 4–6: complete the sentences with NO MORE THAN TWO WORDS from the passage.",
                             instr_mn="1–3: зөв хариултыг сонго. 4–6: текстээс ХОЁРООС ИЛҮҮГҮЙ ҮГ ашиглан өгүүлбэрийг гүйцээ.",
                             passage="For most of the late twentieth century, Europe's overnight trains were in decline. Cheap flights were "
                                     "faster, and rail companies saw sleeper services as expensive to run, since each carriage carries far fewer "
                                     "passengers than a daytime train. Between 2000 and 2015, dozens of routes closed.\n\n"
                                     "Since then, however, night trains have made a surprising comeback. The Austrian operator ÖBB took over "
                                     "several routes that German rail had abandoned and now runs services from Vienna to cities such as Paris and "
                                     "Amsterdam. Demand has been driven largely by concern about the environment: a passenger travelling by "
                                     "train produces a fraction of the carbon emissions of the same journey by plane.\n\n"
                                     "Convenience matters too. A traveller who boards in the evening arrives in the city centre the next morning, "
                                     "saving the cost of a hotel night and avoiding the long security checks at airports. Critics point out that "
                                     "tickets are still often more expensive than flights, and that rolling stock is in short supply, as few "
                                     "manufacturers have built sleeper carriages in recent decades.",
                             questions=[mcq("Why did many night trains close before 2015?", ["Passengers found them uncomfortable",
                                            "They were costly compared with the number of passengers", "Governments banned them"],
                                            "They were costly compared with the number of passengers"),
                                        mcq("What is the main reason for the recent growth in demand?", ["environmental concerns",
                                            "lower ticket prices", "faster journey times"], "environmental concerns"),
                                        mcq("What does the writer say about ÖBB?", ["It built new carriages for German rail",
                                            "It took over routes that another company had given up", "It only operates within Austria"],
                                            "It took over routes that another company had given up"),
                                        gap("Night train passengers save the cost of a ___.", ["hotel night", "hotel"]),
                                        gap("Travellers also avoid long ___ at airports.", ["security checks"]),
                                        gap("New sleeper carriages are scarce because few ___ have built them.", ["manufacturers"])])]),
    ],
    "ielts-writing": [
        dict(slug="task-1-bar-chart", title="Task 1: comparing data in a bar chart", title_mn="1-р даалгавар: баганан график харьцуулах",
             type=LT.writing, skill=S.writing, minutes=25,
             blocks=[(B.rule, "Comparing, not listing", "In a bar chart, group the data: say which categories are highest and lowest, which are "
                      "similar and where the biggest differences are. Use comparatives (twice as many as, slightly higher than) instead of "
                      "listing every number.",
                      "Баганан графикт өгөгдлийг бүлэглэ: аль нь хамгийн өндөр, нам, аль нь төстэй, хаана хамгийн их ялгаа байгааг хэл. "
                      "Тоо бүрийг жагсаахын оронд харьцуулах хэлбэр (twice as many as, slightly higher than) ашигла.", None),
                     (B.vocabulary_list, "Comparison language", None, None,
                      {"items": ["the highest proportion", "by far the most popular", "twice as many as", "slightly lower than",
                                 "a similar figure", "in contrast", "whereas", "the least common"]}),
                     (B.image, "The chart", "The bar chart shows how students at one university travelled to campus in 2024, by "
                      "percentage. Bus: undergraduates 42%, postgraduates 25%. Car: 12%, 30%. Bicycle: 18%, 20%. Walking: 28%, 25%.",
                      None, {"chart": {"type": "bar", "categories": ["Bus", "Car", "Bicycle", "Walking"],
                                       "series": {"Undergraduates": [42, 12, 18, 28], "Postgraduates": [25, 30, 20, 25]}}})],
             exercises=[dict(title="Write your report", type=E.writing_task, skill=S.writing,
                             instr="Summarise the information by selecting and reporting the main features, and make comparisons where relevant. Write at least 150 words.",
                             instr_mn="Гол онцлогуудыг сонгон тайлагнаж, харьцуулалт хийнэ үү. Дор хаяж 150 үг.",
                             questions=[writing("Describe the bar chart showing how undergraduate and postgraduate students travelled to campus in 2024.",
                                                min_words=150)])]),
        dict(slug="task-1-process", title="Task 1: describing a process", title_mn="1-р даалгавар: процесс тайлбарлах",
             type=LT.writing, skill=S.writing, minutes=25,
             blocks=[(B.rule, "Process language", "Describe the stages in order with sequencers (first, next, after that, once, finally). "
                      "Use the passive voice for man-made processes: 'The milk is heated to 72°C'. Your overview states how many stages "
                      "there are and where the process begins and ends.",
                      "Үе шатуудыг дарааллаар нь (first, next, after that, once, finally) тайлбарла. Хүний хийдэг процесст идэвхгүй хэв "
                      "ашигла: 'The milk is heated to 72°C'. Тоймд хэдэн үе шаттай, хаанаас эхэлж хаана дуусахыг бич.", None),
                     (B.example, "Example", "Once the wool has been washed, it is dried and then spun into thread.",
                      "Ноосыг угаасны дараа хатааж, дараа нь ээрч утас болгоно.", None),
                     (B.image, "The diagram", "The diagram shows how airag (fermented mare's milk) is produced: 1) mares are milked "
                      "several times a day; 2) the milk is poured into a leather bag (khukhuur) containing some airag from the previous "
                      "batch; 3) the mixture is stirred thousands of times with a wooden paddle; 4) it is left to ferment for one to "
                      "three days; 5) it is poured into containers and served or sold.", None,
                      {"process": {"steps": ["Mares are milked several times a day", "Milk is poured into a leather bag with airag from the last batch",
                                             "The mixture is stirred thousands of times with a wooden paddle",
                                             "It is left to ferment for 1–3 days", "It is poured into containers and served or sold"]}})],
             exercises=[dict(title="Write your report", type=E.writing_task, skill=S.writing,
                             instr="Summarise the information by selecting and reporting the main features. Write at least 150 words.",
                             instr_mn="Процессын гол үе шатуудыг тайлбарлана уу. Дор хаяж 150 үг.",
                             questions=[writing("Describe the process of making airag, as shown in the diagram.", min_words=150)])]),
        dict(slug="task-2-advantages-disadvantages", title="Task 2: advantages and disadvantages", title_mn="2-р даалгавар: давуу ба сул тал",
             type=LT.writing, skill=S.writing, minutes=40,
             blocks=[(B.rule, "Plan before you write", "Spend 5 minutes planning. Introduction: paraphrase + your position. Body 1: "
                      "advantages with an example. Body 2: disadvantages with an example. Conclusion: weigh them up. If the question "
                      "asks whether advantages outweigh disadvantages, you must give a clear answer.",
                      "5 минут төлөвлө. Удиртгал: асуултыг өөрөөр илэрхийлж, байр сууриа хэл. Гол хэсэг 1: давуу тал, жишээтэй. Гол хэсэг 2: "
                      "сул тал, жишээтэй. Дүгнэлт: жинлэж дүгнэ. Давуу тал сул талаас давамгайлах эсэхийг асуувал тодорхой хариул.", None),
                     (B.vocabulary_list, "Useful phrases", None, None,
                      {"items": ["One major benefit of ... is that", "This is particularly true for", "On the other hand,",
                                 "A further drawback is", "In my view, the benefits clearly outweigh", "To a large extent"]})],
             exercises=[dict(title="Advantages/disadvantages essay", type=E.writing_task, skill=S.writing,
                             instr="Write at least 250 words.", instr_mn="Дор хаяж 250 үг бичнэ үү.",
                             questions=[writing("More and more people are choosing to work from home rather than in an office. "
                                                "Do the advantages of this trend outweigh the disadvantages?",
                                                "Улам олон хүн оффисын оронд гэрээсээ ажиллах болж байна. Энэ хандлагын давуу тал сул талаасаа давамгайлах уу?",
                                                min_words=250)])]),
        dict(slug="task-2-problem-solution", title="Task 2: problem and solution", title_mn="2-р даалгавар: асуудал ба шийдэл",
             type=LT.writing, skill=S.writing, minutes=40,
             blocks=[(B.rule, "Link causes to solutions", "Give two clear causes of the problem, then a realistic solution for each. "
                      "Explain how each solution works and who should be responsible (government, schools, individuals).",
                      "Асуудлын хоёр тодорхой шалтгааныг хэлээд, тус бүрд бодит шийдэл санал болго. Шийдэл хэрхэн ажиллах, хэн хариуцах "
                      "(засгийн газар, сургууль, хувь хүн) ёстойг тайлбарла.", None)],
             exercises=[dict(title="Problem/solution essay", type=E.writing_task, skill=S.writing,
                             instr="Write at least 250 words.", instr_mn="Дор хаяж 250 үг бичнэ үү.",
                             questions=[writing("Air pollution in many large cities, such as Ulaanbaatar, is especially serious in winter. "
                                                "What are the main causes of this problem, and what measures could be taken to solve it?",
                                                "Улаанбаатар зэрэг олон том хотод өвлийн агаарын бохирдол ялангуяа хүнд байдаг. Гол шалтгаан юу вэ, ямар арга хэмжээ авч болох вэ?",
                                                min_words=250)])]),
    ],
    "ielts-speaking": [
        dict(slug="part-1-daily-life", title="Part 1: daily life and free time", title_mn="1-р хэсэг: өдөр тутмын амьдрал, чөлөөт цаг",
             type=LT.speaking, skill=S.speaking, minutes=10,
             blocks=[(B.tip, "Extend naturally", "Avoid one-word answers. Add a reason (because...), a detail (for example...) or a contrast "
                      "(but these days...). Use the present simple for habits and 'used to' for past habits.",
                      "Нэг үгээр бүү хариул. Шалтгаан (because...), дэлгэрэнгүй (for example...) эсвэл эсрэгцүүлэл (but these days...) нэм. "
                      "Зуршилд present simple, өнгөрсөн зуршилд 'used to' ашигла.", None)],
             exercises=[dict(title="Part 1 questions", type=E.speaking_task, skill=S.speaking, instr="Answer each question in 20–30 seconds.",
                             instr_mn="Асуулт бүрт 20–30 секунд хариулна уу.",
                             questions=[speaking("What do you usually do in your free time?"), speaking("Do you prefer mornings or evenings? Why?"),
                                        speaking("Did you use to play any sports when you were a child?"),
                                        speaking("How do you usually celebrate Tsagaan Sar?")])]),
        dict(slug="part-2-describe-a-place", title="Part 2: describe a place", title_mn="2-р хэсэг: газар тайлбарлах",
             type=LT.speaking, skill=S.speaking, minutes=10,
             blocks=[(B.cue_card, "Cue card", "Describe a place in nature that you have visited and enjoyed.\nYou should say:\n"
                      "- where it is\n- when you went there\n- what you did there\nand explain why you enjoyed it.",
                      "Очиж үзээд таалагдсан байгалийн газраа тайлбарлана уу.", {"prep_seconds": 60, "speak_seconds": 120}),
                     (B.tip, "Use your minute", "Write 4–5 key words, one for each bullet point, plus one feeling or story. Use past tenses "
                      "for the visit and descriptive adjectives (breathtaking, remote, peaceful).",
                      "Бэлтгэлийн нэг минутад цэг бүрт 1 түлхүүр үг, нэмээд нэг мэдрэмж эсвэл түүх бич. Аяллаа өнгөрсөн цагаар, "
                      "тодотгох нэр үгээр (breathtaking, remote, peaceful) тайлбарла.", None)],
             exercises=[dict(title="Cue card", type=E.speaking_task, skill=S.speaking, instr="You have 1 minute to prepare. Then speak for 1–2 minutes.",
                             instr_mn="Бэлтгэхэд 1 минут. Дараа нь 1–2 минут ярина.",
                             questions=[speaking("Describe a place in nature that you have visited and enjoyed.")])]),
        dict(slug="part-3-technology", title="Part 3: technology and society", title_mn="3-р хэсэг: технологи ба нийгэм",
             type=LT.speaking, skill=S.speaking, minutes=10,
             blocks=[(B.vocabulary_list, "Language for opinions and speculation", None, None,
                      {"items": ["It largely depends on", "I'd argue that", "There's a strong case for", "On balance,",
                                 "In the long run,", "It's likely that", "Whereas older generations"]})],
             exercises=[dict(title="Discussion", type=E.speaking_task, skill=S.speaking, instr="Answer each question in 40–60 seconds.",
                             instr_mn="Асуулт бүрт 40–60 секунд хариулна уу.",
                             questions=[speaking("How has technology changed the way people communicate with their families?"),
                                        speaking("Should children's use of smartphones be limited? Who should be responsible?"),
                                        speaking("Do you think artificial intelligence will create more jobs than it replaces?")])]),
    ],
}
