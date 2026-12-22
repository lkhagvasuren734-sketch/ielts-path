"""IELTS Academic preparation sample content and the placement assessment."""
from app.models.enums import ContentBlockType as B, ExerciseType as E, LessonType as LT, Skill as S
from app.seed.builder import fix, gap, mcq, speaking, tfng, writing

MUSEUM_MAP = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 640 440' font-family='Arial, sans-serif' font-size='16'>
<rect width='640' height='440' fill='#ffffff'/>
<text x='320' y='28' text-anchor='middle' font-size='18' font-weight='bold' fill='#1d1f21'>City Museum: ground floor</text>
<rect x='60' y='48' width='520' height='330' fill='#f7f7f2' stroke='#333' stroke-width='4'/>
<rect x='60' y='48' width='170' height='110' fill='#e8eef7' stroke='#333' stroke-width='2'/>
<rect x='410' y='48' width='170' height='110' fill='#e8eef7' stroke='#333' stroke-width='2'/>
<rect x='225' y='170' width='190' height='110' fill='#e8eef7' stroke='#333' stroke-width='2'/>
<rect x='60' y='268' width='150' height='110' fill='#e8eef7' stroke='#333' stroke-width='2'/>
<rect x='430' y='268' width='150' height='110' fill='#e8eef7' stroke='#333' stroke-width='2'/>
<g font-size='26' font-weight='bold' fill='#1d1f21' text-anchor='middle'>
<circle cx='145' cy='103' r='20' fill='#fff' stroke='#333' stroke-width='2'/><text x='145' y='112'>C</text>
<circle cx='495' cy='103' r='20' fill='#fff' stroke='#333' stroke-width='2'/><text x='495' y='112'>D</text>
<circle cx='320' cy='225' r='20' fill='#fff' stroke='#333' stroke-width='2'/><text x='320' y='234'>B</text>
<circle cx='135' cy='323' r='20' fill='#fff' stroke='#333' stroke-width='2'/><text x='135' y='332'>A</text>
<circle cx='505' cy='323' r='20' fill='#fff' stroke='#333' stroke-width='2'/><text x='505' y='332'>E</text>
</g>
<rect x='270' y='372' width='100' height='12' fill='#ffffff'/>
<path d='M320 430 L320 392 M308 404 L320 390 L332 404' stroke='#333' stroke-width='3' fill='none'/>
<text x='380' y='420' fill='#1d1f21' font-weight='bold'>Main entrance</text>
<circle cx='320' cy='352' r='7' fill='#d0021b'/><text x='306' y='357' text-anchor='end' fill='#d0021b' font-size='14' font-weight='bold'>You are here</text>
</svg>"""


# Each lesson: (slug, title, title_mn, lesson_type, skill, minutes, blocks[(type, heading, en, mn, data)], exercises[...])
IELTS_MODULES = [
    dict(slug="ielts-listening", title="IELTS Listening", title_mn="IELTS Сонсгол", topic="ielts_listening",
         summary="Sections 1–4, form and note completion, multiple choice and map labelling.",
         summary_mn="1–4-р хэсэг, маягт ба тэмдэглэл бөглөх, олон сонголттой асуулт, газрын зураг тэмдэглэх.",
         lessons=[
             dict(slug="section-1-form-completion", title="Section 1: form completion", title_mn="1-р хэсэг: маягт бөглөх",
                  type=LT.listening, skill=S.listening, minutes=15,
                  blocks=[(B.tip, "Strategy", "Read the form before you listen and predict the type of answer (a number, a name, a date). "
                           "Check the word limit: 'NO MORE THAN TWO WORDS AND/OR A NUMBER'. Spelling counts.",
                           "Сонсохоос өмнө маягтыг уншиж, ямар төрлийн хариулт (тоо, нэр, огноо) орохыг таамагла. Үгийн хязгаарыг шалга. Зөв бичгийн дүрэм чухал.", None)],
                  exercises=[dict(title="Accommodation enquiry", type=E.listening_comprehension, skill=S.listening,
                                  instr="Complete the form. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.",
                                  instr_mn="Маягтыг бөглөнө үү. Хариулт бүрт ХОЁРООС ИЛҮҮГҮЙ ҮГ ба/эсвэл ТОО бичнэ.",
                                  transcript="Receptionist: Good morning, Riverside Student Housing. How can I help?\nStudent: Hi, I'd like to "
                                             "book a room for next semester. My name is Daria Novak, that's N-O-V-A-K.\nReceptionist: Thank you. "
                                             "And which type of room are you looking for?\nStudent: A single room with a private bathroom, if possible.\n"
                                             "Receptionist: Those are 185 pounds per week. When would you like to move in?\nStudent: On the 14th of September.\n"
                                             "Receptionist: Fine. And can I have a contact number?\nStudent: Yes, it's 07700 931 254.\n"
                                             "Receptionist: Lovely. We also require a deposit of 300 pounds, which you can pay online.",
                                  questions=[gap("Surname: ___", ["Novak"]), gap("Room type: single room with a private ___", ["bathroom"]),
                                             gap("Cost per week: £___", ["185"]), gap("Move-in date: ___ September", ["14th", "14", "the 14th"]),
                                             gap("Deposit: £___", ["300"])])]),
             dict(slug="section-2-map-labelling", title="Section 2: map labelling", title_mn="2-р хэсэг: газрын зураг",
                  type=LT.listening, skill=S.listening, minutes=15,
                  blocks=[(B.tip, "Strategy", "Find the starting point on the map and follow directions: opposite, next to, at the end of, "
                           "on your left, in the north-east corner.",
                           "Газрын зураг дээр эхлэх цэгээ олоод чиглэлийг дага: opposite (эсрэг талд), next to (хажууд), at the end of (төгсгөлд).", None)],
                  exercises=[dict(title="Museum tour", type=E.listening_comprehension, skill=S.listening,
                                  instr="Listen to the guide and choose the correct location (A–E) for each place.",
                                  instr_mn="Хөтөчийг сонсоод газар бүрийн зөв байршлыг (A–E) сонгоно уу.",
                                  data={"map": {"description": "Entrance at the bottom. A: left of entrance. B: centre. C: top-left. D: top-right. E: right of entrance."},
                                        "figure_svg": MUSEUM_MAP},
                                  transcript="Guide: Welcome to the city museum. We're standing at the main entrance. On your left, just "
                                             "inside the door, is the gift shop. If you walk straight ahead to the centre of the building, you'll find "
                                             "the dinosaur hall. The café is in the top right-hand corner, and the children's area is opposite the café, "
                                             "in the top left-hand corner. Toilets are on your right as you come in.",
                                  questions=[mcq("Gift shop", ["A", "B", "C", "D", "E"], "A"), mcq("Dinosaur hall", ["A", "B", "C", "D", "E"], "B"),
                                             mcq("Café", ["A", "B", "C", "D", "E"], "D"), mcq("Children's area", ["A", "B", "C", "D", "E"], "C")])]),
         ]),
    dict(slug="ielts-reading", title="IELTS Academic Reading", title_mn="IELTS Академик Унших", topic="ielts_reading",
         summary="Skimming and scanning, True/False/Not Given, matching headings, sentence completion.",
         summary_mn="Гүйлгэж ба хайж унших, True/False/Not Given, гарчиг тааруулах, өгүүлбэр гүйцээх.",
         lessons=[
             dict(slug="tfng", title="True / False / Not Given", title_mn="Үнэн / Худал / Дурдаагүй", type=LT.reading, skill=S.reading, minutes=20,
                  blocks=[(B.rule, "The difference", "TRUE: the text says the same thing. FALSE: the text says the opposite. NOT GIVEN: the text "
                           "doesn't give this information. Don't use your own knowledge.",
                           "TRUE: текстэд яг ийм утгатай. FALSE: текстэд эсрэгээр бичсэн. NOT GIVEN: текстэд энэ мэдээлэл байхгүй. Өөрийн мэдлэгээ бүү ашигла.", None)],
                  exercises=[dict(title="The Gobi bear", type=E.reading_comprehension, skill=S.reading,
                                  instr="Read the passage. Do the statements agree with the information? Choose TRUE, FALSE or NOT GIVEN.",
                                  instr_mn="Эхийг уншаад өгүүлбэрүүд мэдээлэлтэй тохирч байгаа эсэхийг сонгоно уу.",
                                  passage="The Gobi bear, known locally as the mazaalai, is one of the rarest bears in the world. Unlike other "
                                          "brown bears, it lives entirely in desert habitat, surviving on roots, berries and occasionally small "
                                          "rodents. Scientists estimate that fewer than fifty individuals remain, almost all within the Great Gobi "
                                          "Strictly Protected Area in south-western Mongolia. Since 1985, rangers have provided supplementary food "
                                          "at a number of oases during spring, when natural food sources are scarce. Genetic studies conducted in "
                                          "the 2010s suggested that the population has very low genetic diversity, which may threaten its long-term "
                                          "survival. Conservationists have proposed a captive breeding programme, although this remains controversial.",
                                  questions=[tfng("The Gobi bear lives only in desert areas.", "True"),
                                             tfng("The Gobi bear eats mainly meat.", "False", "It survives on roots and berries, occasionally rodents."),
                                             tfng("The population is fewer than fifty.", "True"),
                                             tfng("Supplementary feeding began in the 1990s.", "False", "It began in 1985."),
                                             tfng("A captive breeding programme has already started.", "False", "It has been proposed but remains controversial."),
                                             tfng("Tourists are not allowed to visit the protected area.", "Not Given")])]),
             dict(slug="matching-headings", title="Matching headings", title_mn="Гарчиг тааруулах", type=LT.reading, skill=S.reading, minutes=20,
                  blocks=[(B.tip, "Strategy", "Read the first and last sentence of each paragraph to identify the main idea. Headings summarise the "
                           "whole paragraph, not one detail.", "Догол мөр бүрийн эхний ба сүүлийн өгүүлбэрийг уншиж гол санааг ол. Гарчиг нь нэг дэлгэрэнгүй биш, бүхэл догол мөрийг нэгтгэдэг.", None)],
                  exercises=[dict(title="Urban heat islands", type=E.reading_comprehension, skill=S.reading,
                                  instr="Choose the correct heading for each paragraph.", instr_mn="Догол мөр бүрт тохирох гарчгийг сонгоно уу.",
                                  passage="A. Cities are often several degrees warmer than surrounding rural areas. This phenomenon, known as the "
                                          "urban heat island effect, was first documented in London in the early nineteenth century.\n\n"
                                          "B. The main causes are well understood. Dark surfaces such as asphalt absorb solar radiation, buildings "
                                          "trap heat, and vehicles and air conditioners release waste heat.\n\n"
                                          "C. Several solutions have been tested. Reflective 'cool roofs', street trees and urban parks can reduce "
                                          "local temperatures by up to 4°C.",
                                  questions=[mcq("Paragraph A", ["Ways to cool cities", "Defining a phenomenon", "Reasons for extra heat"], "Defining a phenomenon"),
                                             mcq("Paragraph B", ["Ways to cool cities", "Defining a phenomenon", "Reasons for extra heat"], "Reasons for extra heat"),
                                             mcq("Paragraph C", ["Ways to cool cities", "Defining a phenomenon", "Reasons for extra heat"], "Ways to cool cities")])]),
         ]),
    dict(slug="ielts-writing", title="IELTS Academic Writing", title_mn="IELTS Академик Бичих", topic="ielts_writing",
         summary="Task 1 (charts, graphs, tables, maps, processes) and Task 2 (opinion, discussion, advantages/disadvantages, problem/solution).",
         summary_mn="1-р даалгавар (график, хүснэгт, газрын зураг, процесс) ба 2-р даалгавар (санал бодол, хэлэлцүүлэг, давуу/сул тал, асуудал/шийдэл).",
         lessons=[
             dict(slug="task-1-line-graph", title="Task 1: describing a line graph", title_mn="1-р даалгавар: шугаман график", type=LT.writing,
                  skill=S.writing, minutes=25,
                  blocks=[(B.rule, "Structure", "1) Paraphrase the question. 2) Overview: 2 main trends (no numbers). 3) Body 1 and Body 2: "
                           "key details with data. Write at least 150 words in about 20 minutes. Don't give opinions.",
                           "1) Асуултыг өөрөөр илэрхийл. 2) Ерөнхий тойм: 2 гол чиг хандлага (тоогүй). 3) Гол хэсэг 1, 2: тоо баримттай дэлгэрэнгүй. 150+ үг, ~20 минут. Өөрийн санаа бүү бич.", None),
                          (B.vocabulary_list, "Trend language", None, None,
                           {"items": ["rose sharply", "increased steadily", "fluctuated", "remained stable", "peaked at", "fell to a low of",
                                      "a gradual decline", "a twofold increase"]}),
                          (B.image, "The chart", "The line graph shows the percentage of households with internet access in Mongolia, "
                           "Kazakhstan and South Korea between 2005 and 2020. Mongolia: 10% → 25% → 55% → 72%. Kazakhstan: 15% → 35% → 70% → 85%. "
                           "South Korea: 78% → 92% → 98% → 99% (2005, 2010, 2015, 2020).", None, {"chart": {"type": "line", "years": [2005, 2010, 2015, 2020],
                           "series": {"Mongolia": [10, 25, 55, 72], "Kazakhstan": [15, 35, 70, 85], "South Korea": [78, 92, 98, 99]}}})],
                  exercises=[dict(title="Write your report", type=E.writing_task, skill=S.writing,
                                  instr="Summarise the information by selecting and reporting the main features, and make comparisons where relevant. Write at least 150 words.",
                                  instr_mn="Гол онцлогуудыг сонгон тайлагнаж, шаардлагатай газар харьцуулалт хийн мэдээллийг нэгтгэнэ үү. Дор хаяж 150 үг.",
                                  questions=[writing("Describe the line graph showing household internet access (2005–2020).", min_words=150)])]),
             dict(slug="task-2-opinion", title="Task 2: opinion essay", title_mn="2-р даалгавар: санал бодлын эссэ", type=LT.writing,
                  skill=S.writing, minutes=40,
                  blocks=[(B.rule, "How it is assessed", "Examiners use four criteria: Task Response, Coherence and Cohesion, Lexical Resource, "
                           "and Grammatical Range and Accuracy. Write at least 250 words in about 40 minutes.",
                           "Шалгагч 4 шалгуураар үнэлнэ: Даалгаврын хариулт, Уялдаа холбоо, Үгсийн баялаг, Дүрмийн хүрээ ба нарийвчлал. 250+ үг, ~40 минут.", None)],
                  exercises=[dict(title="Opinion essay", type=E.writing_task, skill=S.writing,
                                  instr="Write at least 250 words.", instr_mn="Дор хаяж 250 үг бичнэ үү.",
                                  questions=[writing("Some people believe that children should start learning a foreign language at primary school, "
                                                     "while others think they should wait until secondary school. Discuss both views and give your own opinion.",
                                                     "Хүүхэд гадаад хэлийг бага ангиас эсвэл дунд ангиас сурч эхлэх ёстой гэсэн хоёр үзлийг хэлэлцэж, өөрийн байр сууриа илэрхийлнэ үү.",
                                                     min_words=250)])]),
         ]),
    dict(slug="ielts-speaking", title="IELTS Speaking", title_mn="IELTS Ярих", topic="ielts_speaking",
         summary="Part 1 familiar topics, Part 2 cue card, Part 3 discussion. Fluency, vocabulary, grammar and pronunciation.",
         summary_mn="1-р хэсэг танил сэдэв, 2-р хэсэг картан даалгавар, 3-р хэсэг хэлэлцүүлэг.",
         lessons=[
             dict(slug="part-1", title="Part 1: familiar topics", title_mn="1-р хэсэг: танил сэдвүүд", type=LT.speaking, skill=S.speaking, minutes=10,
                  blocks=[(B.tip, "Strategy", "Answer in 2–3 sentences: answer + reason + example. Don't memorise answers.",
                           "2–3 өгүүлбэрээр хариул: хариулт + шалтгаан + жишээ. Цээжилсэн хариулт бүү хэрэглэ.", None)],
                  exercises=[dict(title="Part 1 questions", type=E.speaking_task, skill=S.speaking, instr="Answer each question in 20–30 seconds.",
                                  instr_mn="Асуулт бүрт 20–30 секунд хариулна уу.",
                                  questions=[speaking("Do you work or are you a student?"), speaking("What do you like about your hometown?"),
                                             speaking("How often do you use public transport?")])]),
             dict(slug="part-2-cue-card", title="Part 2: cue card", title_mn="2-р хэсэг: картан даалгавар", type=LT.speaking, skill=S.speaking, minutes=10,
                  blocks=[(B.cue_card, "Cue card", "Describe a book that you enjoyed reading.\nYou should say:\n- what the book was\n- when you read it\n"
                           "- what it was about\nand explain why you enjoyed it.", "Таалагдсан номоо тайлбарлана уу.", {"prep_seconds": 60, "speak_seconds": 120})],
                  exercises=[dict(title="Cue card", type=E.speaking_task, skill=S.speaking, instr="You have 1 minute to prepare. Then speak for 1–2 minutes.",
                                  instr_mn="Бэлтгэхэд 1 минут. Дараа нь 1–2 минут ярина.",
                                  questions=[speaking("Describe a book that you enjoyed reading.")])]),
             dict(slug="part-3-discussion", title="Part 3: discussion", title_mn="3-р хэсэг: хэлэлцүүлэг", type=LT.speaking, skill=S.speaking, minutes=10,
                  blocks=[(B.tip, "Strategy", "Part 3 needs longer, more abstract answers. Give opinions, compare, speculate about the future.",
                           "3-р хэсэгт илүү урт, хийсвэр хариулт хэрэгтэй. Санаа бодол илэрхийлж, харьцуулж, ирээдүйг таамагла.", None)],
                  exercises=[dict(title="Discussion", type=E.speaking_task, skill=S.speaking, instr="Answer each question in 40–60 seconds.",
                                  instr_mn="Асуулт бүрт 40–60 секунд хариулна уу.",
                                  questions=[speaking("Do you think people read less now than in the past? Why?"),
                                             speaking("Will e-books completely replace printed books in the future?")])]),
         ]),
]

PLACEMENT = dict(
    slug="placement-b1-plus", title="Placement assessment", title_mn="Түвшин тогтоох шалгалт",
    description="A short placement test (about 30 minutes) in three sections: Grammar, Writing and Listening. It estimates your CEFR "
                "level and builds your learning path. It is NOT an official IELTS score.",
    description_mn="Гурван хэсэгтэй (Дүрэм, Бичих, Сонсох) ойролцоогоор 30 минутын богино шалгалт. Таны CEFR түвшинг тооцоолж, "
                   "суралцах замыг тань гаргана. Энэ нь албан ёсны IELTS оноо БИШ.",
    time_limit=35,
    sections=[
        dict(title="Grammar", skill=S.grammar, type=E.multiple_choice, section="grammar",
             instr="Choose or write the correct answer.", instr_mn="Зөв хариултыг сонгох эсвэл бичнэ үү.",
             questions=[
                 mcq("She ___ to work by bus every day.", ["go", "goes", "is go"], "goes", tag="present_simple", difficulty=1),
                 mcq("I ___ TV when you called.", ["watched", "was watching", "am watching"], "was watching", tag="past_continuous", difficulty=2),
                 mcq("There isn't ___ milk in the fridge.", ["some", "any", "a"], "any", tag="quantifiers", difficulty=1),
                 mcq("She is good ___ mathematics.", ["in", "at", "on"], "at", tag="prepositions", difficulty=2),
                 mcq("I have lived here ___ 2018.", ["for", "since", "from"], "since", tag="present_perfect", difficulty=2),
                 mcq("He is ___ honest man.", ["a", "an", "the"], "an", tag="articles", difficulty=2),
                 mcq("If I ___ you, I would accept the offer.", ["am", "was been", "were"], "were", tag="conditionals", difficulty=3),
                 mcq("The bridge ___ in 1995.", ["built", "was built", "has built"], "was built", tag="passive", difficulty=3),
                 mcq("By the time we arrived, the film ___.", ["started", "had started", "has started"], "had started", tag="past_perfect", difficulty=3),
                 mcq("___ the heavy rain, the match continued.", ["Although", "Despite", "However"], "Despite", tag="linking", difficulty=4),
                 mcq("Not only ___ late, but he also forgot the documents.", ["he arrived", "did he arrive", "arrived he"], "did he arrive", tag="inversion", difficulty=5),
                 gap("The book ___ I borrowed was very interesting. (who / which)", ["which", "that"], tag="relative_clauses", difficulty=3),
                 gap("Complete: He ___ (work) here for ten years, and he still enjoys it.", ["has worked", "has been working", "'s worked"], tag="present_perfect", difficulty=3),
                 fix("Correct the error: She don't like coffee.", ["She doesn't like coffee.", "She does not like coffee."], tag="present_simple"),
                 fix("Correct the error: I am agree with you.", ["I agree with you."], tag="verb_patterns"),
                 fix("Correct the error: He suggested me to apply.", ["He suggested that I apply.", "He suggested that I should apply.", "He suggested applying.", "He suggested I apply."], tag="verb_patterns"),
             ]),
        dict(title="Writing", skill=S.writing, type=E.writing_task, section="writing",
             instr="Write in full sentences. Your answers are scored for grammar accuracy, vocabulary range, and coherence.",
             instr_mn="Бүтэн өгүүлбэрээр бичнэ үү. Дүрмийн нарийвчлал, үгсийн баялаг, уялдаа холбоог үнэлнэ.",
             questions=[
                 writing("Sentence construction: Write ONE sentence using 'although' about the weather in your city.",
                         "Хотынхоо цаг агаарын тухай 'although' ашигласан НЭГ өгүүлбэр бичнэ үү.", min_words=8),
                 writing("Paragraph: Some people prefer to study alone, while others prefer to study in groups. Which do you prefer and why? "
                         "Write 80–120 words.",
                         "Зарим хүмүүс ганцаараа, зарим нь бүлгээрээ суралцахыг илүүд үздэг. Та алийг нь илүүд үздэг вэ, яагаад? 80–120 үг бичнэ үү.",
                         min_words=80),
             ]),
        dict(title="Listening", skill=S.listening, type=E.listening_comprehension, section="listening",
             instr="Listen to each recording (maximum 2 plays), then answer the questions.",
             instr_mn="Бичлэг бүрийг сонсоод (дээд тал нь 2 удаа) асуултад хариулна уу.",
             transcript="Recording 1. Woman: Excuse me, does this bus go to the State Department Store?\nMan: No, this is the number 7. You need "
                        "the number 21. It leaves from the stop across the road, every fifteen minutes.\nWoman: Thanks. How long does it take?\n"
                        "Man: About twenty minutes, depending on traffic.\n\n"
                        "Recording 2. Lecturer: Today I want to discuss sleep. Research shows that adults need between seven and nine hours of "
                        "sleep a night. However, a recent survey of university students found that the average was only six point two hours. "
                        "The main reason students gave was screen use late at night, followed by stress about exams. Interestingly, students "
                        "who exercised at least three times a week reported better sleep quality.",
             questions=[
                 mcq("Which bus does the woman need?", ["7", "21", "15"], "21", difficulty=1),
                 mcq("How often does the bus leave?", ["every 5 minutes", "every 15 minutes", "every 20 minutes"], "every 15 minutes", difficulty=1),
                 gap("The journey takes about ___ minutes.", ["twenty", "20"], difficulty=2),
                 gap("Adults need between seven and ___ hours of sleep.", ["nine", "9"], difficulty=2),
                 gap("Students slept an average of ___ hours.", ["6.2", "six point two"], difficulty=3),
                 mcq("What was the MAIN reason for poor sleep?", ["exam stress", "screen use", "noise"], "screen use", difficulty=3),
                 mcq("Which students reported better sleep?", ["those who studied less", "those who exercised regularly", "those who lived at home"],
                     "those who exercised regularly", difficulty=3),
             ]),
    ],
)

ACADEMIC_VOCAB = [
    ("analyse", "verb", "to examine something in detail", "задлан шинжлэх", "The study analyses data from 20 countries.", "/ˈænəlaɪz/"),
    ("approach", "noun", "a way of dealing with something", "арга барил", "We need a new approach to the problem.", "/əˈprəʊtʃ/"),
    ("evidence", "noun", "facts that show something is true", "нотолгоо", "There is strong evidence for this claim.", "/ˈevɪdəns/"),
    ("factor", "noun", "one of the things that cause a situation", "хүчин зүйл", "Cost is an important factor.", "/ˈfæktə/"),
    ("significant", "adjective", "important or large enough to notice", "мэдэгдэхүйц", "a significant rise in prices", "/sɪɡˈnɪfɪkənt/"),
    ("decline", "noun", "a decrease in amount or quality", "бууралт", "a sharp decline in sales", "/dɪˈklaɪn/"),
    ("fluctuate", "verb", "to change frequently in level", "хэлбэлзэх", "Prices fluctuated throughout the year.", "/ˈflʌktʃueɪt/"),
    ("consequence", "noun", "a result of an action", "үр дагавар", "Pollution has serious consequences.", "/ˈkɒnsɪkwəns/"),
    ("sustainable", "adjective", "able to continue without harming the environment", "тогтвортой", "sustainable development", "/səˈsteɪnəbl/"),
    ("perspective", "noun", "a way of thinking about something", "өнцөг, үзэл", "from a global perspective", "/pəˈspektɪv/"),
]
