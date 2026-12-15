"""IELTS Writing sets with the task types of the real test (all prompts, figures and numbers are our own):
Task 1 = line graph, bar chart, pie charts, before/after plan or process diagram; Task 2 = opinion, discussion,
advantages/disadvantages, two-part question or problem/solution essay."""
from app.seed.ielts_sets_lib import writing_part
from app.seed.ielts_writing_figs import bar_chart, line_chart, pie_pair, plan_pair, process

SUM = "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."


def t1(prompt, svg):
    p = writing_part(1, f"{prompt} {SUM}")
    p["figure_svg"] = svg
    return p


def t2(prompt):
    return writing_part(2, prompt)


# Set 1 ---------------------------------------------------------------------------------------------------------
LINE_1 = line_chart("Average hours per week spent on four activities by teenagers, 2000-2020", [2000, 2005, 2010, 2015, 2020],
                    [("Watching TV", [14, 13, 11, 8, 6]), ("Using the internet", [2, 6, 11, 16, 19]), ("Playing sport", [7, 7, 6, 6, 8]), ("Reading for pleasure", [5, 4, 4, 3, 2])],
                    20, 5, "Hours per week")
# Set 2 ---------------------------------------------------------------------------------------------------------
BEFORE_2 = [(10, 10, 130, 90, "Reception", "#fde8d8"), (150, 10, 170, 90, "Book shelves", "#e3efd8"), (10, 110, 130, 80, "Toilets", "#e8e8f5"),
            (150, 110, 170, 80, "Reading area", "#d8e8f5"), (10, 200, 310, 90, "Book shelves", "#e3efd8")]
AFTER_2 = [(10, 10, 90, 90, "Reception", "#fde8d8"), (110, 10, 210, 90, "Cafe", "#fff2c2"), (10, 110, 100, 80, "Toilets", "#e8e8f5"),
           (120, 110, 200, 80, "Computer zone", "#d8f0ee"), (10, 200, 150, 90, "Book shelves", "#e3efd8"), (170, 200, 150, 90, "Reading area", "#d8e8f5")]
PLAN_2 = plan_pair("Ground floor of a town library before and after refurbishment", "Before", "After", BEFORE_2, AFTER_2)
# Set 3 ---------------------------------------------------------------------------------------------------------
PROC_3 = process("How glass bottles are recycled", ["Used bottles are collected from bins", "Bottles are sorted by colour", "Bottles are crushed into small pieces",
                                                      "Pieces are cleaned and filtered", "Glass is melted in a furnace at 1,500 degrees", "Molten glass is shaped in moulds",
                                                      "New bottles are cooled slowly", "Bottles are checked and delivered"])

# Sets 4-10 -----------------------------------------------------------------------------------------------------
BAR_4 = bar_chart("Percentage of adults who took part in four types of adult education, 2010 and 2022", ["Languages", "Computing", "Cooking", "Business skills"],
                  [("2010", [18, 25, 9, 22]), ("2022", [24, 17, 21, 30])], 40, 10, "Percentage of adults")
PIE_5 = pie_pair("Sources of electricity in one country (%)", "1995", "2023",
                 [("Coal", 52), ("Gas", 28), ("Nuclear", 14), ("Renewables", 6)], [("Coal", 12), ("Gas", 31), ("Nuclear", 17), ("Renewables", 40)])
BEFORE_6 = [(10, 10, 310, 60, "Main road", "#e5e5e5"), (10, 80, 90, 80, "Farm", "#e3efd8"), (110, 80, 100, 80, "Houses", "#fde8d8"), (220, 80, 100, 80, "Houses", "#fde8d8"),
            (10, 170, 150, 120, "Fields", "#eef5df"), (170, 170, 150, 120, "Woodland", "#cfe5cf")]
AFTER_6 = [(10, 10, 310, 60, "Main road (widened)", "#e5e5e5"), (10, 80, 90, 80, "Supermarket", "#fff2c2"), (110, 80, 100, 80, "Houses", "#fde8d8"), (220, 80, 100, 80, "Flats", "#f5d8e8"),
           (10, 170, 150, 120, "Car park", "#e8e8f5"), (170, 170, 150, 120, "Woodland", "#cfe5cf")]
PLAN_6 = plan_pair("The village of Millbrook in 1990 and today", "1990", "Today", BEFORE_6, AFTER_6)
LINE_7 = line_chart("Percentage of households in one country with each type of heating, 1980-2020", [1980, 1990, 2000, 2010, 2020],
                    [("Coal or wood", [45, 30, 16, 8, 4]), ("Gas", [30, 42, 52, 55, 48]), ("Electricity", [20, 24, 28, 31, 38]), ("Heat pump", [0, 0, 1, 3, 9])], 60, 10, "Percentage of households")
PROC_8 = process("How chocolate is made from cocoa beans", ["Cocoa pods are picked by hand", "Beans are removed and left to ferment for a week", "Beans are dried in the sun",
                                                          "Beans are roasted and the shells removed", "Beans are ground into a thick paste", "Sugar and milk are added to the paste",
                                                          "Mixture is stirred and heated for hours", "Chocolate is cooled in moulds and wrapped"])
BAR_9 = bar_chart("Average monthly spending of students in two cities (pounds)", ["Rent", "Food", "Transport", "Leisure", "Books"],
                  [("City A", [420, 180, 60, 90, 40]), ("City B", [310, 200, 95, 120, 55])], 500, 100, "Pounds per month")
BEFORE_10 = [(10, 10, 310, 70, "Sea", "#cfe3f5"), (10, 90, 100, 90, "Beach", "#fdf0c8"), (120, 90, 200, 90, "Fishing village", "#fde8d8"), (10, 190, 310, 100, "Forest", "#cfe5cf")]
AFTER_10 = [(10, 10, 310, 70, "Sea", "#cfe3f5"), (10, 90, 100, 90, "Beach", "#fdf0c8"), (120, 90, 100, 90, "Hotel", "#f5d8e8"), (230, 90, 90, 90, "Harbour", "#d8e8f5"),
            (10, 190, 150, 100, "Car park", "#e8e8f5"), (170, 190, 150, 100, "Forest (smaller)", "#cfe5cf")]
PLAN_10 = plan_pair("An island before and after tourist development", "Before", "After", BEFORE_10, AFTER_10)

WRITING = {
    1: [t1("The graph shows the average number of hours per week that teenagers in one country spent on four activities between 2000 and 2020.", LINE_1),
        t2("Some people think that the best way to reduce traffic in cities is to ban private cars from the city centre. To what extent do you agree or disagree?")],
    2: [t1("The two plans show the ground floor of a town library before and after a refurbishment.", PLAN_2),
        t2("Some people believe that children should start learning a foreign language at primary school. Others think it is better to wait until secondary school. Discuss both views and give your own opinion.")],
    3: [t1("The diagram shows the process by which used glass bottles are recycled into new bottles.", PROC_3),
        t2("In many countries, more and more people are choosing to live alone. Do the advantages of this trend outweigh the disadvantages?")],
    4: [t1("The chart shows the percentage of adults in one country who took part in four types of adult education in 2010 and 2022.", BAR_4),
        t2("Many adults return to education later in life. Why do you think they do this? Do you think this is a positive or negative development?")],
    5: [t1("The pie charts show the sources of the electricity produced in one country in 1995 and 2023.", PIE_5),
        t2("In many cities, noise is a serious problem for residents. What are the causes of this problem, and what measures could be taken to reduce it?")],
    6: [t1("The plans show the village of Millbrook in 1990 and how it looks today.", PLAN_6),
        t2("Some people think that the best way to improve public health is to increase the number of sports facilities. Others think that other measures are more important. Do you agree or disagree?")],
    7: [t1("The graph shows the percentage of households in one country that used each of four types of heating between 1980 and 2020.", LINE_7),
        t2("Some people say that museums and art galleries should be free for everyone. Others believe visitors should pay. Discuss both views and give your own opinion.")],
    8: [t1("The diagram shows how chocolate is made from cocoa beans.", PROC_8),
        t2("Nowadays many people buy products online instead of in local shops. Do the advantages of this trend outweigh the disadvantages?")],
    9: [t1("The chart shows the average monthly spending of students in two cities on five items.", BAR_9),
        t2("Some young people leave their home town to study or work in another country. What are the reasons for this? Is it a positive or negative development for the home country?")],
    10: [t1("The plans show an island before and after it was developed for tourism.", PLAN_10),
         t2("Many people believe that tourism damages the environment of popular places. What problems does tourism cause, and what can be done to solve them?")],
}


# ---- What a correct Task 1 answer must report (checked automatically) and the numbers that appear in each figure ----
_UP = r"\b(rose|rise|rises|rising|risen|increas\w*|grew|grow\w*|climb\w*|went up|doubl\w*|tripl\w*|surg\w*|jump\w*|gain\w*|improv\w*|more|higher|up|boost\w*|reach\w*|got to|getting to|expand\w*|popular)\b"
_DOWN = r"\b(fell|fall\w*|decreas\w*|declin\w*|drop\w*|dropp\w*|reduc\w*|went down|shr[au]nk|plung\w*|dwindl\w*|less|lower|lost|lose|dip\w*|fewer|only|down|slump\w*|collaps\w*)\b"
_STABLE = r"\b(stable|steady|stayed|stays|remain\w*|fluctuat\w*|little change|constant|similar|unchanged|slightly|barely|not change|not changed|did not change much|didn't change|nearly the same|about the same|almost the same|same)\b"
_NEW = r"\b(new|added|replac\w*|introduc\w*|built|install\w*|convert\w*|creat\w*|construct\w*|instead|now|become|became|turned|developed|opened|open|has|have|there is|there are|include\w*|stands?|appear\w*|put|made|where)\b"
_LESS = r"\b(smaller|reduc\w*|shrunk|decreas\w*|less|narrow\w*|fewer|half|cut|lost|moved|relocat\w*|removed|disappear\w*|small|shrink\w*|limited|gone)\b"
_SAME = r"\b(unchanged|same|remain\w*|stay\w*|not (been )?changed|kept|did not (change|move)|didn't (change|move)|not (change|move)\w*|no change|still|as before|identical)\b"


def kp(pid, en, mn, *pats):
    return {"id": pid, "en": en, "mn": mn, "all": list(pats)}


def _step(pid, en, mn, pat):
    return kp(pid, en, mn, pat)


KEY = {
    1: ([kp("tv", "TV viewing fell (14 to 6 hours)", "Зурагт үзэх хугацаа буурсан (14-өөс 6 цаг)", r"\b(tv|television)\b", _DOWN),
         kp("net", "Internet use rose sharply (2 to 19 hours)", "Интернэт хэрэглээ огцом өссөн (2-оос 19 цаг)", r"\binternet\b", _UP),
         kp("sport", "Sport stayed roughly stable (6-8 hours)", "Спорт ойролцоогоор тогтвортой байсан (6-8 цаг)", r"\bsports?\b", _STABLE),
         kp("read", "Reading fell (5 to 2 hours)", "Ном унших хугацаа буурсан (5-аас 2 цаг)", r"\b(reading|read|books)\b", _DOWN),
         kp("cross", "Internet overtook TV around 2010", "Интернэт 2010 орчим зурагтыг гүйцсэн", r"\b2010\b", r"\b(same|equal|overtook|overtaken|surpass\w*|exceed\w*|level|11|caught up|passed|more than)\b")],
        [14, 13, 11, 8, 6, 2, 6, 11, 16, 19, 7, 6, 8, 5, 4, 3, 20]),
    2: ([kp("cafe", "A cafe replaced part of the book area", "Кафе номын талбайн нэг хэсгийг сольсон", r"\b(cafe|café)\b", _NEW),
         kp("comp", "A computer zone replaced the old reading area", "Компьютерийн бүс хуучин уншлагын талбайг сольсон", r"\bcomputers?\b", _NEW),
         kp("recep", "Reception became smaller", "Хүлээн авах хэсэг жижиг болсон", r"\breception\b", _LESS),
         kp("shelves", "Book shelves were reduced", "Номын тавиур цөөрсөн", r"\b(book ?shelves|shelves|shelf|shelving|books|bookshelves)\b", _LESS),
         kp("toilets", "The toilets did not change", "Бие засах газар өөрчлөгдөөгүй", r"\btoilets?\b", _SAME)], []),
    3: ([_step("collect", "Bottles are collected", "Савыг цуглуулна", r"\b(collect\w*|gather\w*|bins?|brought|taken from)\b"), _step("sort", "Sorted by colour", "Өнгөөр нь ялгана", r"\b(sort\w*|colou?r)\b"),
         _step("crush", "Crushed into small pieces", "Жижиг хэсэг болгон бутлана", r"\b(crush\w*|smash\w*|broken|small pieces)\b"),
         _step("clean", "Cleaned and filtered", "Цэвэрлэж шүүнэ", r"\b(clean\w*|filter\w*|wash\w*)\b"),
         _step("melt", "Melted in a furnace at 1,500 degrees", "Зууханд 1,500 градуст хайлуулна", r"\b(melt\w*|furnace|heated)\b"),
         _step("mould", "Shaped in moulds", "Хэлбэрт цутгана", r"\b(mould\w*|mold\w*|shap\w*)\b"),
         _step("cool", "Cooled slowly", "Аажуу хөргөнө", r"\bcool\w*"), _step("check", "Checked and delivered", "Шалгаж хүргэнэ", r"\b(check\w*|inspect\w*|deliver\w*)\b")], []),
    4: ([kp("lang", "Languages rose (18% to 24%)", "Хэл суралцагч өссөн (18%-иас 24%)", r"\blanguages?\b", _UP),
         kp("comp", "Computing fell (25% to 17%)", "Компьютер буурсан (25%-иас 17%)", r"\bcomputing\b", _DOWN),
         kp("cook", "Cooking more than doubled (9% to 21%)", "Хоол хийх хоёр дахин илүү өссөн (9%-иас 21%)", r"\bcooking\b", _UP),
         kp("bus", "Business skills rose to the highest figure (30%)", "Бизнесийн ур чадвар хамгийн өндөр болсон (30%)", r"\bbusiness\b", _UP + "|\\b(biggest|largest|highest|top|most)\\b"),
         kp("top", "Computing was highest in 2010 and business in 2022", "2010-д компьютер, 2022-д бизнес тэргүүлсэн", r"\b(highest|most popular|largest|biggest|greatest|top|peak\w*|main|leading)\b")],
        [18, 25, 9, 22, 24, 17, 21, 30, 40]),
    5: ([kp("coal", "Coal fell from 52% to 12%", "Нүүрс 52%-иас 12% болж буурсан", r"\bcoal\b", _DOWN),
         kp("ren", "Renewables rose from 6% to 40%", "Сэргээгдэх эрчим хүч 6%-иас 40% болж өссөн", r"\brenewables?\b", _UP),
         kp("big", "Renewables became the largest source in 2023", "2023-д сэргээгдэх эрчим хүч тэргүүлэх эх үүсвэр болсон", r"\b(largest|biggest|main|leading|most important|greatest|dominant)\b"),
         kp("gas", "Gas rose slightly (28% to 31%)", "Хий бага зэрэг өссөн (28%-иас 31%)", r"\bgas\b", _UP + "|" + _STABLE),
         kp("nuc", "Nuclear rose slightly (14% to 17%)", "Цөмийн эрчим хүч бага зэрэг өссөн (14%-иас 17%)", r"\bnuclear\b", _UP + "|" + _STABLE)],
        [52, 28, 14, 6, 12, 31, 17, 40, 100]),
    6: ([kp("super", "A supermarket replaced the farm", "Ферм дээр супермаркет баригдсан", r"\bsupermarkets?\b", _NEW),
         kp("flats", "Flats replaced some houses", "Зарим байшинг орон сууцаар сольсон", r"\bflats?\b", _NEW),
         kp("road", "The main road was widened", "Гол зам өргөссөн", r"\broad\b", r"\b(widen\w*|wider|broader|expanded|enlarged|bigger|larger|more lanes)\b"),
         kp("park", "A car park replaced the fields", "Талбайн оронд зогсоол бий болсон", r"\bcar ?park\b", _NEW),
         kp("wood", "The woodland did not change", "Ойн хэсэг өөрчлөгдөөгүй", r"\b(woodland|wood|forest)\b", _SAME)], [1990]),
    7: ([kp("coal", "Coal or wood fell sharply (45% to 4%)", "Нүүрс, мод огцом буурсан (45%-иас 4%)", r"\b(coal|wood)\b", _DOWN),
         kp("gas", "Gas rose to a peak (55% in 2010) then fell", "Хий 2010-д дээд цэгтээ (55%) хүрээд буурсан", r"\bgas\b", _UP + "|" + _DOWN),
         kp("elec", "Electricity rose (20% to 38%)", "Цахилгаан өссөн (20%-иас 38%)", r"\belectric\w*", _UP),
         kp("pump", "Heat pumps appeared and reached 9%", "Дулааны насос гарч ирээд 9% болсон", r"\bheat ?pumps?\b", r"\b(rose|rise|increas\w*|grew|appear\w*|introduc\w*|9|from (zero|nothing)|began|more|use\w*|exist\w*|popular|started)\b"),
         kp("peak", "Gas was the most common type from 1990", "1990 оноос хий хамгийн түгээмэл болсон", r"\bgas\b", r"\b(most|highest|largest|dominant|popular|common|leading|peak\w*|55|52)\b")],
        [45, 30, 16, 8, 4, 42, 52, 55, 48, 20, 24, 28, 31, 38, 0, 1, 3, 9, 60]),
    8: ([_step("pick", "Pods are picked by hand", "Тосгуурыг гараар түүнэ", r"\bpick\w*|harvest\w*"), _step("ferment", "Beans are fermented for a week", "Үрийг долоо хоног исгэнэ", r"\bferment\w*"),
         _step("dry", "Dried in the sun", "Наранд хатаана", r"\bdr(y|ied|ying)\b"), _step("roast", "Roasted and shells removed", "Шарж, хальсыг нь авна", r"\broast\w*"),
         _step("grind", "Ground into a paste", "Нунтаглаж зуурмаг болгоно", r"\b(grind|ground|grinding|paste)\b"), _step("add", "Sugar and milk are added", "Элсэн чихэр, сүү нэмнэ", r"\b(sugar|milk)\b"),
         _step("stir", "Stirred and heated for hours", "Хэдэн цаг хутгаж халаана", r"\b(stir\w*|heat\w*|mix\w*)\b"), _step("mould", "Cooled in moulds and wrapped", "Хэвэнд хөргөж, боодог", r"\b(mould\w*|mold\w*|wrap\w*|cool\w*)\b")], []),
    9: ([kp("rent", "Rent is the biggest cost and higher in City A (420 v 310)", "Түрээс хамгийн их зардал бөгөөд А хотод өндөр (420 vs 310)", r"\brent\b", r"\b(higher|more|highest|largest|biggest|most|420|310|than)\b"),
         kp("food", "Food costs slightly more in City B (200 v 180)", "Хоолны зардал B хотод бага зэрэг өндөр (200 vs 180)", r"\bfood\b", r"\b(higher|more|slightly|200|180|than)\b"),
         kp("trans", "Transport is higher in City B (95 v 60)", "Тээврийн зардал B хотод өндөр (95 vs 60)", r"\btransport\b", r"\b(higher|more|95|60|than|greater)\b"),
         kp("leis", "Leisure spending is higher in City B (120 v 90)", "Чөлөөт цагийн зардал B хотод өндөр (120 vs 90)", r"\bleisure\b", r"\b(higher|more|120|90|than|greater)\b"),
         kp("books", "Books are the smallest cost in both cities", "Ном хамгийн бага зардал", r"\bbooks?\b", r"\b(lowest|least|smallest|40|55|small|minimal|less)\b")],
        [420, 180, 60, 90, 40, 310, 200, 95, 120, 55, 500]),
    10: ([kp("hotel", "A hotel was built where the fishing village was", "Загасчдын тосгоны оронд зочид буудал баригдсан", r"\bhotels?\b", _NEW),
          kp("harbour", "A harbour was added", "Боомт нэмэгдсэн", r"\b(harbou?r|port|marina)\b", _NEW),
          kp("carpark", "A car park was built", "Автомашины зогсоол баригдсан", r"\bcar ?park\b", _NEW),
          kp("forest", "The forest became smaller", "Ой жижгэрсэн", r"\b(forest|woodland)\b", _LESS),
          kp("beach", "The beach did not change", "Далайн эрэг өөрчлөгдөөгүй", r"\bbeach\b", _SAME)], []),
}
for _n, (_pts, _nums) in KEY.items():
    WRITING[_n][0]["key_points"] = _pts
    WRITING[_n][0]["figure_numbers"] = _nums
    WRITING[_n][0]["kind"] = {2: "plan", 6: "plan", 10: "plan", 3: "process", 8: "process"}.get(_n, "chart")


# ---- Model answers (our own text, built to the Band 7-8 profile in app/services/writing_benchmark.py). Shown only after submitting. ----
MODEL = {
    1: ["""The line graph compares the average number of hours per week that teenagers in one country spent on four activities between 2000 and 2020.

Overall, internet use rose dramatically, while time spent watching TV and reading declined. Sport, by contrast, remained relatively stable throughout the period.

In 2000, television was by far the most popular activity at 14 hours a week, followed by sport at 7 hours and reading at 5 hours. Internet use stood at only 2 hours. Over the next ten years, TV viewing fell steadily to 11 hours, whereas internet use climbed to the same figure, so that the two activities were level in 2010.

After that, the gap widened in the opposite direction. The internet continued to rise, reaching 19 hours in 2020, while television dropped to just 6 hours. Reading time also declined gradually, from 5 hours to only 2, whereas sport stayed within a narrow range of 6 to 8 hours and finished at 8 hours, slightly higher than TV. Overall, the changes meant that the internet had replaced television as the main way in which teenagers spent their free time.""",
        """Traffic congestion is a growing problem in many cities, and some people argue that private cars should be banned from city centres. I partly agree with this view, because the benefits are considerable, although a complete ban would not suit every city.

On the one hand, a ban on cars would make city centres cleaner and safer. Exhaust fumes are a major cause of breathing problems, and fewer vehicles would mean less pollution and fewer accidents. For example, when Oslo restricted cars in parts of its centre, air quality improved and more people chose to walk or cycle. In addition, the space previously used for roads and parking could be turned into parks and pedestrian areas, which would make the city more pleasant to live in. Furthermore, fewer cars would make streets quieter, which benefits residents and encourages local shops and cafes to put tables outside.

On the other hand, a ban is only realistic where there is an excellent alternative. Elderly people, disabled residents and shop owners who receive deliveries still depend on vehicles, and if public transport is unreliable, a ban would simply cause hardship. Moreover, businesses might lose customers who are unwilling to arrive without a car. For this reason, I believe that a gradual approach, such as high parking charges, low-emission zones and better buses and trams, would be more effective than an immediate ban. Some cities have therefore combined restrictions with tram lines or bike-sharing schemes, so that people have a realistic choice.

In conclusion, restricting private cars in the centre can bring real benefits for health and quality of life, but I only agree with a ban if affordable public transport is available first. Governments should therefore plan the alternatives carefully before any restrictions begin.""" ],
    2: ["""The two plans show how the ground floor of a town library changed after a refurbishment.

Overall, the library became more modern, with a new cafe and a computer zone, while the area devoted to books was reduced.

Before the work, the entrance led to a large reception desk in the top-left corner, with book shelves beside it. The toilets and a reading area occupied the middle row, and a long area of book shelves filled the whole of the bottom.

After the refurbishment, the reception became much smaller, and a cafe replaced the shelves that had been next to it. The toilets stayed in the same place, but the reading area was replaced by a computer zone. The book shelves at the bottom were reduced to about half their size, and the reading area was moved into the space that this created. As a result, visitors can now read, work on computers and have a drink on the same floor. In total, the layout became more open, and the cafe is the largest new feature.""",
        """Whether children should begin learning a foreign language in primary school or later is widely debated. While some people believe that an early start is essential, others argue that secondary school is more appropriate. In my opinion, primary school is the better time to begin, provided that the lessons are informal and enjoyable.

Those who support a later start make two main points. First, young children are still learning to read and write in their own language, so a second language might confuse them. Second, primary teachers are usually generalists, and there may be a shortage of qualified language teachers. As a result, children could develop poor pronunciation or lose interest. These concerns are understandable, but they can be solved through better training and by using simple songs and games. Teachers who lack training may also have too little time in a crowded timetable.

On the other hand, research suggests that young children absorb sounds and vocabulary far more naturally than teenagers. Learning a language also improves memory and concentration, benefits that last into adulthood. For example, children who hear a second language from the age of six often speak with a more natural accent and feel less afraid of making mistakes. Moreover, early lessons give them many more years of practice, which is an enormous advantage in a world where international communication is increasingly important. In addition, children who start early are usually more curious about other cultures, which makes them more open-minded adults.

In conclusion, although a later start has some practical advantages, I believe that the benefits of beginning at primary school are greater, as long as the classes are lively and taught by well-prepared teachers. Governments should therefore invest in teacher training as well as in new materials.""" ],
    3: ["""The diagram illustrates how used glass bottles are recycled into new ones in a process that has eight stages.

Overall, the process is a continuous cycle that begins with collection and ends with the delivery of finished bottles, and the most important stage is the melting of the glass in a furnace.

First, used bottles are collected from bins and taken to a recycling plant. Next, they are sorted by colour, so that clear, green and brown glass are kept separate. The bottles are then crushed into small pieces, which are cleaned and filtered to remove labels and other waste.

After that, the clean glass is melted in a furnace at a temperature of 1,500 degrees. The molten glass is then shaped in moulds to form new bottles, and these are cooled slowly so that they do not break. Finally, the bottles are checked and delivered to the companies that will fill them. In this way, glass can be used again and again without losing its quality, which reduces waste and saves energy.""",
        """In many countries, more and more people are choosing to live alone, and this trend has both benefits and drawbacks. In my view, the advantages outweigh the disadvantages, although the negative effects should not be ignored.

The main advantage is independence. Living alone allows people to make their own decisions about their time, money and daily routine, and many find that this helps them to concentrate on their careers or studies. For example, a young professional who lives alone can work late or study without disturbing anyone. In addition, people who live alone often develop practical skills such as budgeting and cooking, which increases their self-confidence. Many people also enjoy the peace and privacy of their own home, which can reduce stress after a busy day. Moreover, living alone gives people the freedom to invite friends when they wish and to enjoy quiet time when they need it.

However, there are also drawbacks. Loneliness is the most serious one, particularly for elderly people, who may go for days without speaking to anyone, and research links isolation to poor mental health. Furthermore, living alone is expensive, because one person has to pay all the rent and bills, which is a considerable burden when housing costs are high. This trend can also increase the demand for housing and put pressure on city budgets. In some countries, governments are already building small flats and community centres for single residents to reduce the problem.

In conclusion, although loneliness and cost are genuine problems, I believe that independence and personal development are more valuable, especially if communities provide social activities that keep people connected. Overall, people who live alone should make an effort to stay in touch with friends and family to avoid isolation.""" ],
}
for _n, (_t1a, _t2a) in MODEL.items():
    WRITING[_n][0]["model_answer"] = _t1a
    WRITING[_n][1]["model_answer"] = _t2a


MODEL.update({
    4: ["""The bar chart compares the percentage of adults in one country who took part in four types of adult education in 2010 and in 2022.

Overall, languages, cooking and business skills all became more popular, while computing was the only subject that lost participants. Business skills were the most popular course at the end of the period.

In 2010, computing was the most popular subject, attracting 25% of adults, followed by business skills at 22% and languages at 18%. Cooking was by far the least popular at just 9%.

By 2022, the picture had changed considerably. Participation in business skills rose to 30%, which was the highest figure in the chart, and languages increased to 24%. Cooking more than doubled, from 9% to 21%, whereas computing fell to 17%, so that it became the least popular of the four courses. In short, adults are now more interested in practical and social skills than in technical ones. The overall gap between the most and least popular subjects also became smaller, from 16 percentage points in 2010 to 13 in 2022, which shows that participation became more evenly spread.""",
        """Many adults decide to return to education later in life. There are several reasons for this trend, and in my opinion it is a very positive development for both individuals and society.

The main reason is the need to keep up with a changing job market. Technology is altering almost every profession, so workers often have to learn new skills to keep their jobs or to change career. For example, a bank clerk may study computing in the evenings in order to move into a better-paid position. Another reason is personal fulfilment, which is difficult to measure but very important to many people. Some adults left school early or never had the chance to go to university, and they return simply because they want to prove to themselves that they can succeed.

The benefits are considerable. Adults who study are usually more confident and more productive at work, and employers gain staff with up-to-date knowledge. Moreover, education improves mental health and gives older people a purpose and a social life. For instance, retired people who join language classes often make new friends and stay active for longer.

However, there are some drawbacks. Courses can be expensive, and adults who are working and raising children may find it hard to balance their time, and employers do not always allow them time off to attend classes. This can cause stress and, in some cases, lead them to give up. Governments could reduce this problem by offering grants and flexible evening or online courses.

In conclusion, adults return to study mainly for career and personal reasons, and I believe that this is a positive trend, provided that education is affordable and flexible enough for people with busy lives."""],
    5: ["""The two pie charts show the sources of electricity in one country in 1995 and in 2023.

Overall, there was a dramatic shift from coal to renewable energy over the period, and renewables became the largest source in 2023.

In 1995, coal was the main source and produced more than half of the country's electricity, at 52%. Gas came next with 28%, followed by nuclear power at 14%, whereas renewable sources provided only 6%.

By 2023, the situation had changed completely. Coal fell sharply to just 12%, while renewables rose more than six times to 40%, making them the leading source. Gas increased slightly to 31%, and nuclear power also rose a little, from 14% to 17%. As a result, the country relied far less on coal and much more on cleaner sources than it had done almost thirty years earlier. It is also noticeable that renewables were more than twice as important as gas in 2023, although they had been the smallest source in 1995, which confirms how quickly the energy mix changed during this period and shows a clear move towards cleaner and more modern technology.""",
        """Noise is a serious problem for many people who live in large cities. In my opinion, the main causes are transport and construction, and the problem can be reduced if governments and citizens act together.

The most important cause is traffic. Cars, buses, motorbikes and aircraft produce constant noise, especially during rush hour and near airports. A second cause is building work, as cities expand and new roads and apartments are built, often at night. In addition, loud music from bars and neighbours can disturb residents, particularly in crowded areas where people live close together.

The effects can be serious. Noise makes it hard to sleep and concentrate, particularly for shift workers and elderly residents, and research links long-term exposure to stress, high blood pressure and poor performance at school. For example, children who study near busy roads often find it more difficult to learn to read.

There are several possible solutions. Firstly, governments could limit the hours when building work may take place and punish companies that break these rules. Secondly, they could encourage quieter transport, such as electric vehicles and trams, and build barriers or plant trees along busy roads. Thirdly, councils could introduce quiet zones near hospitals and schools, with fines for drivers who use their horns unnecessarily. At the individual level, people can show more consideration by keeping music low after ten o'clock and by using public transport.

In conclusion, traffic, construction and loud entertainment are the main causes of urban noise, and I believe that stricter rules combined with quieter transport and better planning of new neighbourhoods would greatly improve the quality of life in cities for all residents, especially children and elderly people."""],
    6: ["""The two plans show how the village of Millbrook changed between 1990 and the present day.

Overall, the village became much more developed and commercial, with shops and flats replacing farmland, while the woodland remained the same.

In 1990, the main road ran along the top of the village. Below it, there was a farm on the left and two areas of houses in the middle and on the right. There were open fields in the south-west and a large area of woodland in the south-east.

Today, the main road is wider than before. A supermarket has replaced the farm on the left, and the houses on the right have been replaced by flats, whereas the central houses are unchanged. The fields in the south-west have been turned into a car park for the supermarket. The woodland has not changed, so the south-east of the village looks the same as it did in 1990. In general, the changes meet the needs of shoppers and drivers, while the amount of land used for farming has disappeared completely.""",
        """Some people think that increasing the number of sports facilities is the best way to improve public health, while others believe that different measures are more important. In my opinion, sports facilities are useful, but they are not enough on their own.

On the one hand, good facilities make exercise easier. If people have a swimming pool, a park or a gym near their homes, they are more likely to be active, and regular exercise reduces the risk of heart disease and obesity. For example, when a city builds free sports grounds for young people, more teenagers play sport and fewer spend all of their free time indoors. In addition, sports clubs bring communities together, which also benefits mental health.

On the other hand, facilities alone do not change habits. Many people already have access to a gym but never use it, because they are tired after work or lack motivation. Moreover, health depends strongly on diet, sleep and stress. Governments could therefore achieve more by teaching children about healthy eating at school, by taxing sugary drinks and by making fast food less attractive. Cheap, high-quality healthcare and early screening for disease are equally important, because they help people to stay healthy for longer and to treat problems at an early stage.

For these reasons, I believe that a combined approach is best. Sports facilities should be built, but they should be supported by education and by policies that make healthy food affordable, because prevention is cheaper and more effective than treating illness later.

In conclusion, although sports facilities can improve public health, I disagree that they are the best solution on their own, because lifestyle and healthcare also play a major role."""],
    7: ["""The line graph shows the percentage of households in one country that used four types of heating between 1980 and 2020.

Overall, the use of coal and wood fell dramatically, while electricity and heat pumps became more common. Gas was the most popular type of heating from 1990 onwards, although its share dropped at the end of the period.

In 1980, coal or wood was the most common form of heating, used by 45% of households, followed by gas at 30% and electricity at 20%. Over the next forty years, coal and wood declined steadily and consistently to only 4%, which was the lowest figure on the graph. By contrast, gas rose to 42% in 1990 and then continued to increase, peaking at 55% in 2010, before falling back to 48% in 2020.

Electricity grew gradually from 20% to 38% over the whole period. Heat pumps were not used at all until 2000, but they rose slowly to 3% in 2010 and then to 9% in 2020. In total, the percentage of households using the two older fuels combined fell by more than half, whereas modern electric systems together reached nearly half of all homes by 2020.""",
        """Some people say that museums and art galleries should be free for everyone, while others think that visitors should pay. In this essay, I will discuss both views, and I believe that free access to the main collections is the better approach.

Those who support free entry argue that culture should be open to all. If tickets are expensive, families with low incomes may never visit, and children from poorer backgrounds would miss the chance to learn about history and art. For example, in London, many national museums are free, and they attract millions of visitors each year, including many students. Free access also encourages people to return more often, which increases public interest in culture.

On the other hand, supporters of charging believe that museums need money to survive. Looking after collections, paying staff and organising exhibitions are very expensive, and governments do not always provide enough funding. Moreover, people sometimes value things more when they have paid for them, so entrance fees may attract visitors who are really interested. Revenue from tickets can be used to improve displays and to buy new works, and this can make the visit more interesting for everyone.

In my opinion, the best solution is a compromise. Permanent collections should be free, so that everyone can enjoy them, while special exhibitions could have a fee. In addition, museums can raise money through shops, cafes and donations, which reduces the need for high ticket prices.

In conclusion, both views have strong arguments, but I believe that access to culture is too important to be limited by price, and free entry to the main collections should be the rule, with extra charges only for special events."""],
    8: ["""The diagram shows the eight stages in the production of chocolate from cocoa beans.

Overall, the process begins with the harvest of cocoa pods on the farm and ends with the packaging of the finished chocolate, and it involves a combination of drying, heating and mixing.

First, the cocoa pods are picked by hand, and the beans are removed from them. These beans are then left to ferment for about a week. After that, they are dried in the sun.

Next, the dried beans are roasted, and their shells are removed. The beans are then ground into a thick paste. In the following stage, sugar and milk are added to this paste, and the mixture is stirred and heated for several hours so that it becomes smooth. Finally, the liquid chocolate is poured into moulds, cooled and wrapped, ready to be sold. In total, the whole process takes many days, and the long fermenting and heating stages are the ones that most affect the final taste and texture of the chocolate.""",
        """Nowadays, many people buy products online instead of in local shops. I believe that the advantages of this trend outweigh the disadvantages, although local communities may suffer.

The main advantage is convenience. Customers can compare prices from several sellers in a few minutes, order at any time of the day and have goods delivered to their door. This is particularly useful for people who are elderly, disabled or live far from a shopping centre. In addition, online shops often offer lower prices, because they do not pay the high rents of a city-centre store. For example, a student can buy a textbook online for half of the price in a bookshop.

However, there are some disadvantages. Local shops lose customers and may close, which reduces the number of jobs and makes high streets less lively. Furthermore, buying online means that people cannot see or try a product, so they sometimes receive items of poor quality that must be returned. Delivery vehicles also add to traffic and pollution, and personal data can be misused by dishonest websites.

Despite these problems, I think that the benefits are greater, because most people gain time and money, and the problems can be reduced by sensible rules and by good advice for customers. Governments can help local shops by supporting them to sell online as well, and they can regulate delivery services to reduce their effect on the environment. Consumers can also protect themselves by using trusted websites, reading reviews and choosing safe payment methods.

In conclusion, online shopping offers convenience and savings that are valuable to most people, and although it has costs for local businesses and the environment, I believe that its advantages are more important."""],
    9: ["""The bar chart compares the average amount of money that students spent each month on five items in two cities.

Overall, rent was by far the largest expense in both cities and was higher in City A, whereas students in City B spent more on every other item.

In City A, students paid 420 pounds a month for rent, compared with 310 pounds in City B. The remaining items cost much less. Food was the second largest expense in both cities, at 180 pounds in City A and slightly more, at 200 pounds, in City B.

Students in City B also spent more than those in City A on transport, at 95 pounds against 60 pounds, and on leisure, at 120 pounds compared with 90 pounds. Books were the lowest cost in both cities, at 40 pounds in City A and 55 pounds in City B. Taken together, the total monthly spending of a student was very similar in the two cities, because the higher rent in City A was balanced by higher costs elsewhere in City B, especially for leisure and transport.""",
        """Some young people leave their home town to study or work in another country. There are several reasons for this, and I believe that the effect on the home country is mostly negative, although it can bring some benefits.

The main reason is better opportunities. Universities and companies abroad often offer higher-quality education, better salaries and more advanced technology than are available at home. For example, a talented engineer from a small country may move abroad because there are few jobs in his field. Other young people go in order to experience a different culture or to escape political and economic problems.

For the home country, the loss of educated young people is a serious problem. Governments spend large amounts on training doctors, teachers and engineers, but if they leave, the country does not benefit from its investment. This is often called a brain drain, and it can slow economic development and leave hospitals and schools short of staff.

On the other hand, there are some advantages. Emigrants often send money to their families, which increases the income of the home country, and many return after some years with new skills, ideas and international contacts, which can help to start new businesses at home. Countries such as India have built successful technology industries partly because of returning workers.

In my opinion, governments should try to keep their talented young people by improving wages and working conditions, and by offering incentives for those who return. In conclusion, young people leave mainly in search of better opportunities, and although the home country gains some money and experience, I believe that the overall effect is negative unless the brain drain is controlled."""],
    10: ["""The two plans show an island before and after it was developed for tourism.

Overall, the island changed from a quiet fishing community into a tourist destination, with a hotel, a harbour and a car park replacing the village, while the beach remained the same.

Before the development, the north of the island was bordered by the sea. Below it, there was a beach on the left and a small fishing village on the right, and a large forest covered the whole of the south of the island.

After the development, the beach has not changed, but a hotel stands where the fishing village used to be. A harbour has been added on the right-hand side, next to the hotel, and a car park has been built in the south-west. As a result, the forest is much smaller than before, because part of it was cleared to make space for the car park. In general, the island is now more accessible to visitors, although the natural area has been reduced.""",
        """Many people believe that tourism damages the environment of popular places. In this essay, I will describe the main problems that tourism causes and suggest some solutions, because I believe that these problems can be managed.

The most serious problem is pollution. Aeroplanes, coaches and cruise ships release large amounts of carbon dioxide, and tourists produce a lot of rubbish, which often ends up in rivers and seas. A second problem is the damage to natural habitats. Hotels and roads are built on forests and beaches, and visitors can harm wildlife and fragile places, for example by walking on coral reefs or leaving the paths in national parks. Finally, too many visitors can use up local water and energy, so that residents suffer, and prices for local housing and food often rise because of the demand from visitors.

There are several ways to solve these problems. Firstly, governments can limit the number of visitors to the most sensitive places and charge an entrance fee, which can be used to protect the environment. Venice and some Pacific islands already apply such controls. Secondly, hotels should be required to use renewable energy, recycle their waste and save water, and new buildings should be kept away from protected areas. Thirdly, tourists themselves can be encouraged to travel by train, stay in local guesthouses and follow rules such as taking all their rubbish home.

In my opinion, tourism does not need to be stopped, because it provides jobs and income for many communities. However, it must be managed carefully.

In conclusion, pollution, habitat loss and overcrowding are the main environmental problems caused by tourism, and I believe that visitor limits, strict building rules and responsible behaviour can reduce them significantly."""],
})
for _n, (_t1a, _t2a) in MODEL.items():
    WRITING[_n][0]["model_answer"] = _t1a
    WRITING[_n][1]["model_answer"] = _t2a
