"""Listening and writing sections of the level exams from B1 upwards.

The grammar section is drawn from the level's units (see units._exam_questions). The listening section is
played with the browser's text-to-speech from the transcript (2 plays, like an exam). The writing section is
scored straight away with the automatic rubric; AI feedback is added when it is configured.
"""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

B1 = dict(
    listening=dict(
        title="Part 2 · Listening: a new sports centre", title_mn="2-р хэсэг · Сонсгол: шинэ спорт төв",
        transcript=(
            "Presenter: Good morning and welcome to City Radio. Today I'm talking to Oyunaa Batbold, the manager of the new "
            "Sky Sports Centre, which opened last month in the Khan-Uul district. Oyunaa, how has the first month been?\n"
            "Oyunaa: Really busy! We expected about two hundred members in the first month, but over five hundred people have "
            "joined already. The swimming pool has been the most popular part, especially in the evenings.\n"
            "Presenter: What can people do there apart from swimming?\n"
            "Oyunaa: We have a gym, two basketball courts and a climbing wall. Next month we're going to start yoga classes, and "
            "in spring we're planning to open an outdoor running track.\n"
            "Presenter: And how much does it cost?\n"
            "Oyunaa: A monthly membership is sixty thousand tugriks. Students pay forty thousand if they show their student card. "
            "Children under twelve can swim for free on Saturday mornings if they come with an adult.\n"
            "Presenter: That sounds great. Is it easy to get there?\n"
            "Oyunaa: Yes. Buses number 7 and 22 stop right outside. We don't have a big car park yet, so I'd recommend the bus, "
            "especially after six o'clock when it gets very crowded.\n"
            "Presenter: Thank you, Oyunaa. And good luck!"),
        questions=[
            M("When did the sports centre open?", ["last week", "last month", "last year"], "last month"),
            M("How many people have joined so far?", ["about two hundred", "over five hundred", "about one thousand"], "over five hundred"),
            M("Which part of the centre has been the most popular?", ["the gym", "the climbing wall", "the swimming pool"], "the swimming pool"),
            M("What will start next month?", ["yoga classes", "a running track", "basketball lessons"], "yoga classes"),
            G("Students pay ___ thousand tugriks a month.", ["forty", "40"]),
            TF("Children under twelve can always swim for free.", "False"),
            G("Oyunaa recommends coming by ___.", ["bus", "the bus"]),
            TF("The centre has a very large car park.", "False"),
        ]),
    writing=("Part 3 · Writing. Write an email to an English-speaking friend about a place in your city where people "
             "go in their free time. Say what people can do there, when you last went and what happened, and why your friend "
             "would enjoy it. Write at least 120 words.",
             "3-р хэсэг · Бичих. Англиар ярьдаг найздаа өөрийн хотын хүмүүс чөлөөт цагаа өнгөрөөдөг нэг газрын тухай имэйл бичнэ үү. "
             "Тэнд юу хийж болох, хамгийн сүүлд хэзээ очиж юу болсон, найз тань яагаад таалагдах талаар бичнэ. 120-оос доошгүй үг.", 120),
)

B2 = dict(
    listening=dict(
        title="Part 2 · Listening: working from home", title_mn="2-р хэсэг · Сонсгол: гэрээсээ ажиллах",
        transcript=(
            "Interviewer: Dr Ganbold, your team has just finished a two-year study on people who work from home. What did you find?\n"
            "Dr Ganbold: The headline result is that most people are more productive at home, but only up to a point. People who "
            "worked from home three days a week performed best. Those who had been working from home every day for more than a "
            "year reported feeling isolated, and their productivity had actually fallen slightly.\n"
            "Interviewer: Why do you think that is?\n"
            "Dr Ganbold: Mainly because they had lost informal contact with colleagues. A lot of problem-solving happens in "
            "quick conversations that nobody plans. If you had asked me before the study, I would have said technology could "
            "replace that, but it can't, at least not completely.\n"
            "Interviewer: Were there any surprises?\n"
            "Dr Ganbold: Yes. We assumed parents with young children would find home working hardest, but in fact it was young "
            "employees living alone who struggled most. Many of them said they wished they had more chances to learn from "
            "experienced colleagues.\n"
            "Interviewer: What would you advise companies to do?\n"
            "Dr Ganbold: Don't force everyone into the office, but have one or two fixed days when whole teams are in together. "
            "By the end of next year, I expect most large companies will have adopted a model like that."),
        questions=[
            M("How long did the study last?", ["one year", "two years", "three years"], "two years"),
            M("Who performed best?", ["people working from home every day", "people working from home three days a week",
                                     "people working only in the office"], "people working from home three days a week"),
            M("Why did full-time home workers become less productive?", ["They had poor internet.", "They lost informal contact with colleagues.",
                                                                       "They worked longer hours."], "They lost informal contact with colleagues."),
            TF("Before the study, Dr Ganbold believed technology could replace unplanned conversations.", "True"),
            M("Which group struggled most?", ["parents with young children", "managers", "young employees living alone"], "young employees living alone"),
            G("Young employees wanted more chances to learn from ___ colleagues.", "experienced"),
            M("What does Dr Ganbold recommend?", ["Everyone should return to the office.", "Teams should have fixed office days together.",
                                                 "Companies should close their offices."], "Teams should have fixed office days together."),
            TF("Dr Ganbold says the study was paid for by a technology company.", "Not Given"),
        ]),
    writing=("Part 3 · Writing. Some people think that working or studying from home is better than going to an office or "
             "school. Others disagree. Discuss both views and give your own opinion, with examples. Write at least 150 words.",
             "3-р хэсэг · Бичих. Зарим хүн гэрээсээ ажиллах, суралцах нь оффис, сургуульд явахаас дээр гэж үздэг. Зарим нь санал нийлдэггүй. "
             "Хоёр талын үзлийг хэлэлцээд, жишээ ашиглан өөрийн байр сууриа илэрхийлнэ үү. 150-аас доошгүй үг.", 150),
)

C1 = dict(
    listening=dict(
        title="Part 2 · Listening: a lecture on language loss", title_mn="2-р хэсэг · Сонсгол: хэл устах тухай лекц",
        transcript=(
            "Lecturer: Of the roughly seven thousand languages spoken today, linguists estimate that around forty per cent are "
            "endangered. What is perhaps less widely understood is that languages rarely disappear because speakers are forced to "
            "abandon them. Far more often, it is parents who, wanting the best for their children, choose to raise them in a "
            "more widely spoken language.\n"
            "Having said that, the picture is not entirely bleak. Take Welsh. In the mid-twentieth century it appeared to be in "
            "terminal decline. What reversed this was not any single policy but a combination of factors: Welsh-medium schools, "
            "a television channel, and, crucially, the language becoming associated with opportunity rather than with the past.\n"
            "Not all revival efforts succeed, however. Were a community to rely solely on classroom teaching, the language would, "
            "in all likelihood, remain something children study rather than something they live in. The research suggests that "
            "the decisive factor is whether the language is used at home and in everyday social life.\n"
            "Technology plays an ambiguous role here. Admittedly, the internet has spread a handful of dominant languages. Yet it "
            "has also allowed small communities to publish, record and connect in ways that would have been unthinkable a generation "
            "ago. So, rather than asking whether technology helps or harms, we should be asking who controls it and for what purpose."),
        questions=[
            M("According to the lecturer, what proportion of languages are endangered?", ["about 7 per cent", "about 40 per cent",
                                                                                       "about 70 per cent"], "about 40 per cent"),
            M("What is the most common reason languages disappear?", ["Governments ban them.", "Parents choose another language for their children.",
                                                                     "Speakers move abroad."], "Parents choose another language for their children."),
            M("What was crucial in the revival of Welsh?", ["a single strong law", "the language becoming linked to opportunity",
                                                           "teaching it only in universities"], "the language becoming linked to opportunity"),
            TF("The lecturer believes classroom teaching alone is usually enough to save a language.", "False"),
            G("The decisive factor is whether the language is used at home and in everyday ___ life.", "social"),
            M("How does the lecturer describe the role of technology?", ["entirely harmful", "ambiguous", "entirely positive"], "ambiguous"),
            M("What question does the lecturer suggest we should ask?", ["whether technology helps or harms",
                                                                        "who controls technology and why", "how many languages are online"],
              "who controls technology and why"),
            TF("Welsh is now spoken by more people than English in Wales.", "Not Given"),
        ]),
    writing=("Part 3 · Writing. 'Governments should spend money on protecting minority languages and traditional culture rather "
             "than on attracting international business.' To what extent do you agree or disagree? Give reasons and relevant "
             "examples. Write at least 200 words.",
             "3-р хэсэг · Бичих. «Засгийн газар олон улсын бизнес татахын оронд цөөнхийн хэл, уламжлалт соёлыг хамгаалахад мөнгө зарцуулах ёстой.» "
             "Та үүнтэй хэр зэрэг санал нийлэх вэ? Шалтгаан, жишээгээр баталгаажуулна уу. 200-аас доошгүй үг.", 200),
)

C2 = dict(
    listening=dict(
        title="Part 2 · Listening: a debate on cities and nature", title_mn="2-р хэсэг · Сонсгол: хот ба байгалийн тухай мэтгэлцээн",
        transcript=(
            "Chair: Our question tonight is whether cities should be allowed to keep growing. Professor Hart, you've argued that "
            "they should.\n"
            "Hart: I have, though not, I should stress, at any cost. Per person, city dwellers tend to use less energy than people "
            "in rural areas: they drive less and live in smaller, shared buildings. Were we to spread the same population across the "
            "countryside, the damage to habitats would be far greater. The problem isn't growth as such; it's badly planned growth.\n"
            "Chair: Ms Delgerma, you're not convinced.\n"
            "Delgerma: Not entirely. The figures Professor Hart cites are averages, and averages conceal a great deal. Wealthy urban "
            "households consume vastly more than poor rural ones, flights included. And it's all very well to talk about planning, "
            "but in practice, much of the growth in Asian and African cities is informal: people arrive long before any plan does.\n"
            "Hart: That's a fair point, and I'd concede that planning has often lagged behind reality. But the answer, surely, is "
            "better planning, not trying to halt a movement of people that has been going on for two centuries.\n"
            "Delgerma: I'm not suggesting we halt it. What I'm saying is that we should invest far more in smaller towns, so that "
            "moving to a megacity is a choice rather than the only option. Had governments done that thirty years ago, cities like "
            "Ulaanbaatar wouldn't be struggling with air pollution on the scale they are today."),
        questions=[
            M("What is Professor Hart's main position?", ["Cities should grow at any cost.", "Cities should grow, but with good planning.",
                                                          "City growth should be stopped."], "Cities should grow, but with good planning."),
            M("Why, according to Hart, do city dwellers use less energy?", ["They earn less.", "They drive less and share buildings.",
                                                                           "They have more parks."], "They drive less and share buildings."),
            M("What is Delgerma's criticism of Hart's figures?", ["They are out of date.", "Averages hide big differences.",
                                                                 "They only cover Europe."], "Averages hide big differences."),
            TF("Delgerma says much urban growth in Asia and Africa happens before any plan exists.", "True"),
            M("What does Hart concede?", ["Planning has often lagged behind reality.", "Cities use more energy than villages.",
                                          "Migration should be halted."], "Planning has often lagged behind reality."),
            G("Delgerma wants more investment in smaller ___.", "towns"),
            M("What does Delgerma believe about Ulaanbaatar?", ["Its pollution is mainly caused by industry.",
                                                               "Earlier investment in small towns would have reduced its problems.",
                                                               "It should stop growing immediately."],
              "Earlier investment in small towns would have reduced its problems."),
            TF("Both speakers agree that people should be prevented from moving to cities.", "False"),
        ]),
    writing=("Part 3 · Writing. Write an essay responding to this statement: 'The benefits of rapid urbanisation are "
             "overstated; the costs are borne by those least able to bear them.' Evaluate the argument, consider counter-arguments, "
             "and reach a clear, well-supported conclusion. Write at least 220 words.",
             "3-р хэсэг · Бичих. «Хурдацтай хотжилтын ашиг тусыг хэтрүүлдэг; түүний зардлыг хамгийн эмзэг хүмүүс үүрдэг.» гэсэн санааны талаар эссэ "
             "бичнэ үү. Аргументыг үнэлж, эсрэг байр суурийг авч үзээд, сайн нотолсон тодорхой дүгнэлт хийнэ үү. 220-оос доошгүй үг.", 220),
)

A0 = dict(
    reading=dict(
        title="Part 2 · Reading: meet my family", title_mn="2-р хэсэг · Унших: миний гэр бүлтэй танилц",
        passage=("Hello! My name is Nomin and I am eleven. I live in Ulaanbaatar with my mother, my father and my little brother. "
                 "My mother is a teacher. Her school is near our flat. My father is a driver. He gets up at five o'clock every day. "
                 "My brother is six and he likes football. I like music. I can play the piano, but I can't sing. "
                 "At the weekend we visit my grandmother. She makes very good dumplings."),
        questions=[M("How old is Nomin?", ["nine", "eleven", "sixteen"], "eleven"), M("What is Nomin's father's job?", ["teacher", "driver", "doctor"], "driver"),
                   M("What does her brother like?", ["music", "football", "dumplings"], "football"), TF("Nomin can sing.", "False"),
                   G("The family visits grandmother at the ___.", ["weekend"])]),
    listening=dict(
        title="Part 3 · Listening: at the market", title_mn="3-р хэсэг · Сонсгол: зах дээр",
        transcript=("Seller: Good morning! Can I help you? Girl: Yes, please. How much are these apples? Seller: They are three thousand tugrik a kilo. "
                    "Girl: That's cheap. I'd like two kilos, please. Seller: Anything else? Girl: Yes, I want some bread. Is this bread fresh? "
                    "Seller: Yes, it is. It's two thousand tugrik. Girl: OK, I'll take one. How much is that altogether? Seller: Eight thousand tugrik."),
        questions=[M("What does the girl buy?", ["apples and bread", "milk and eggs", "shoes"], "apples and bread"), M("How much are the apples a kilo?", ["two thousand", "three thousand", "eight thousand"], "three thousand"),
                   M("How many kilos of apples does she want?", ["one", "two", "three"], "two"), TF("The bread is not fresh.", "False"),
                   G("The total is ___ thousand tugrik.", ["eight", "8"])]),
    writing=("Part 4 · Writing. Write 5 sentences about yourself: your name, your age, where you live, your family and one thing you like doing.",
             "4-р хэсэг · Бичих. Өөрийнхөө тухай 5 өгүүлбэр бич: нэр, нас, хаана амьдардаг, гэр бүл, дуртай нэг зүйл.", 25),
)

SECTIONS = {"A0": A0, "B1": B1, "B2": B2, "C1": C1, "C2": C2}
