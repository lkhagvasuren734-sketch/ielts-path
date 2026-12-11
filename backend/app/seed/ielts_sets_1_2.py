"""IELTS practice sets 1 and 2 (original texts)."""
from app.seed.ielts_sets_lib import make_test, part, speaking_parts, writing_part
from app.seed.ielts_tests_data import R1, R2

# ---------------- SET 1 ----------------
S1_LA = """Secretary: Good morning, Lakeside Sailing Club.
Caller: Hello. I'd like to join one of your beginner courses.
Secretary: Certainly. Could I take your name?
Caller: It's Priya Nair. The surname is spelled N, A, I, R.
Secretary: Thank you. What's your address?
Caller: Flat 12, Orchard Court, on Mill Road.
Secretary: And a phone number?
Caller: 07700 415 236.
Secretary: Lovely. Our beginner course runs for six weeks and starts on the ninth of May. Lessons are on Wednesday evenings from half past six.
Caller: How much does it cost?
Secretary: The course is one hundred and twenty pounds, and that includes the hire of a life jacket and a wetsuit.
Caller: Do I need to be able to swim?
Secretary: Yes, you must be able to swim fifty metres. We ask everyone to bring a certificate or take a short test on the first evening.
Caller: Fine. Is there parking at the club?
Secretary: There's a small car park, but it fills up quickly, so many members leave their cars at the library and walk.
Caller: Thanks. One last question. Do I need to bring anything?
Secretary: Just a towel and a waterproof jacket."""
S1_LB = """Presenter: Good afternoon, everyone. Today I'm going to talk about keeping bees in cities, which has become surprisingly popular over the last ten years.
People often assume that bees need open countryside, but in fact city bees often do better. Parks, gardens and balconies offer a wide variety of flowers, and because winters in cities are slightly warmer, the bees can start collecting nectar earlier in the year.
Of course, there are concerns. Some residents worry that bees will sting their children. In practice, honey bees are gentle unless they are disturbed, and most stings happen when people try to move a hive without proper training. For that reason, anyone who wants to keep bees should attend a beginners' course, which usually lasts two days.
The equipment is not cheap. A basic hive costs about one hundred and fifty pounds, and a protective suit adds another sixty. However, the rewards can be generous. A single healthy hive can produce around twenty kilograms of honey in a good summer.
Finally, an important point about location. The best place for a hive is a sunny spot facing south, protected from strong wind. Many beekeepers choose a rooftop, because it keeps the hives away from people and pets, but you need the building owner's permission first."""
SET1 = {
    "listening": [
        part("Section 1: Sailing club enquiry", "1-р хэсэг: Дарвуулт онгоцны клуб", [
            ("g", "Surname: ___", ["Nair"], "Spelled N-A-I-R."), ("g", "Address: Flat 12, Orchard Court, ___ Road", ["Mill"], "Mill Road."),
            ("g", "Phone number: 07700 415 ___", ["236"], "415 236."), ("g", "Course length: ___ weeks", ["6", "six"], "Six weeks."),
            ("g", "Start date: ___ May", ["9th", "9", "ninth", "the ninth"], "The ninth of May."), ("g", "Lessons on ___ evenings", ["Wednesday", "Wednesdays"], "Wednesday evenings."),
            ("g", "Cost: £___", ["120", "one hundred and twenty"], "One hundred and twenty pounds."), ("g", "Cost includes hire of a life jacket and a ___", ["wetsuit"], "Life jacket and wetsuit."),
            ("g", "Must be able to swim ___ metres", ["50", "fifty"], "Fifty metres."), ("g", "Bring a towel and a waterproof ___", ["jacket"], "A towel and a waterproof jacket."),
        ], script=S1_LA, minutes=8),
        part("Section 2: Keeping bees in cities", "2-р хэсэг: Хотод зөгий тэжээх", [
            ("m", "Why do city bees often do well?", ["There are fewer flowers", "There is a variety of flowers", "There are no predators"], "B", "Parks, gardens and balconies offer a wide variety of flowers."),
            ("m", "Most bee stings happen when people", ["wear dark clothes", "move a hive without training", "stand near the entrance"], "B", "Stings happen when people try to move a hive without proper training."),
            ("m", "A beginners' course usually lasts", ["one day", "two days", "one week"], "B", "Usually two days."),
            ("m", "A healthy hive can produce about", ["ten kilograms", "twenty kilograms", "thirty kilograms"], "B", "Around twenty kilograms in a good summer."),
            ("m", "Why do many beekeepers choose a rooftop?", ["It is warmer", "It is cheaper", "It keeps hives away from people"], "C", "It keeps the hives away from people and pets."),
            ("g", "A basic hive costs about £___", ["150", "one hundred and fifty"], "About one hundred and fifty pounds."),
            ("g", "A protective ___ costs another £60", ["suit"], "A protective suit adds sixty."),
            ("g", "The best hive position faces ___", ["south"], "A sunny spot facing south."),
            ("g", "The hive should be protected from strong ___", ["wind"], "Protected from strong wind."),
            ("g", "For a rooftop you need the building owner's ___", ["permission"], "You need the owner's permission."),
        ], script=S1_LB, minutes=8),
    ],
    "reading": [
        part("Reading Passage 1: The return of the beaver", "Унших эх 1: Минж буцаж ирж байна", [
            ("t", "Beavers disappeared from Britain before the seventeenth century.", "true", "Wiped out by the sixteenth century."),
            ("t", "Beavers were hunted only for their meat.", "false", "Hunted for fur and a medicinal substance."),
            ("t", "Beaver dams can reduce the risk of flooding downstream.", "true", "Wetlands store water during heavy rain."),
            ("t", "All farmers have been compensated for damage caused by beavers.", "not given", "Compensation schemes are only suggested."),
            ("t", "Beavers are now found on every river in England.", "not given", "Only 'some English rivers' are mentioned."),
            ("m", "Paragraph B is mainly about", ["problems for landowners", "how beavers change the landscape", "a decision about the future"], "B", "Dams, ponds and water storage."),
            ("m", "Paragraph D is mainly about", ["problems for landowners", "how beavers change the landscape", "a decision about the future"], "A", "Flooded fields and lost trees."),
            ("m", "Paragraph E is mainly about", ["problems for landowners", "how beavers change the landscape", "a decision about the future"], "C", "Government policy and what happens next."),
            ("g", "Young trout benefit from the cool, deep ___ created by dams.", ["pools"], "'cool, deep pools'."),
            ("g", "Simple measures such as ___ can control the water level.", ["pipes"], "'pipes that control the water level'."),
        ], passage=R1, limit="one", what="sentences", minutes=20),
        part("Reading Passage 2: Learning in a digital age", "Унших эх 2: Дижитал эриний суралцахуй", [
            ("m", "Paragraph B is mainly about", ["mixed evidence about results", "the problem of distraction", "judging online sources"], "A", "It compares computer use with test scores."),
            ("m", "Paragraph C is mainly about", ["mixed evidence about results", "the problem of distraction", "judging online sources"], "B", "Tablets can also show games and social media."),
            ("m", "Paragraph D is mainly about", ["mixed evidence about results", "the problem of distraction", "judging online sources"], "C", "Teenagers struggle to tell reliable information from advertising."),
            ("y", "Technology always improves students' exam results.", "no", "It does not automatically improve results."),
            ("y", "Teaching students to judge sources is as important as teaching grammar.", "yes", "It should be taught as carefully as spelling or grammar."),
            ("y", "Device-free hours should be introduced in all schools.", "not given", "Only some schools have tried them."),
            ("y", "Technology has no useful place in the classroom.", "no", "Paragraph E lists several benefits."),
            ("g", "Technology lets teachers see at once which topics a class has not ___.", ["understood"], "'has not understood'."),
            ("g", "Technology gives pupils in ___ areas access to expert teachers.", ["remote"], "'pupils in remote areas'."),
            ("g", "Some schools have introduced device-free ___.", ["hours"], "'device-free hours'."),
        ], passage=R2, limit="one", what="sentences", minutes=20),
    ],
    "writing": [
        writing_part(1, "The table shows how students at one university travelled to campus in 2015 and 2025 (% of students). Summarise the information by selecting and reporting the main features, and make comparisons where relevant.",
                     "Method      2015   2025\nCar           40     25\nBus           35     30\nBicycle        5     15\nWalking       20     30"),
        writing_part(2, "Some people believe that university education should be free for everyone. Others think students should pay for it. Discuss both views and give your own opinion."),
    ],
    "speaking": speaking_parts(
        ["Where is your hometown, and what do you like about it?", "Do you prefer to study in the morning or in the evening? Why?", "How often do you use public transport?", "What kind of music do you enjoy?"],
        "Describe a person who has influenced you.\nYou should say: who this person is, how you know them, what they did, and explain why they influenced you.",
        ["Why do some people find it difficult to change their habits?", "Do you think older people can learn new skills as quickly as younger people?", "How might the way people learn change in the future?"]),
}

# ---------------- SET 2 ----------------
S2_LA = """Adviser: Good afternoon, Bridge Language School.
Student: Hello. I'm interested in an evening Spanish class.
Adviser: Of course. May I have your name?
Student: Tomasz Wieczorek. That's W, I, E, C, Z, O, R, E, K.
Adviser: Thank you, Mr Wieczorek. Which level are you?
Student: I've done a little, so probably elementary.
Adviser: Our elementary class meets on Tuesdays and Thursdays from seven until nine in the evening, in Room 4.
Student: How long is the course?
Adviser: Eight weeks, beginning on the third of October.
Student: And the fee?
Adviser: It's two hundred and ten pounds. The textbook is extra and costs twenty-five pounds, but you can buy it second-hand from the student shop.
Student: Is there a discount?
Adviser: Yes. If you register before the twentieth of September you receive ten per cent off.
Student: Excellent. Can I pay by card?
Adviser: Certainly. Or at the desk, in cash. We're open until six every weekday.
Student: Thank you. My email is t dot wieczorek at mailbox dot com."""
S2_LB = """Librarian: Hello, everyone, and thank you for coming. I'd like to talk about how public libraries are changing.
Many people think that libraries are quiet places that simply lend books, and that fewer people use them every year. In fact, our visitor numbers have risen by about a fifth since we reorganised the building three years ago.
The main reason is that the library is now a community space. The ground floor has a café and a children's area, and we host free courses in computer skills on Monday mornings. On Saturdays we offer a homework club, which is especially popular with teenagers who do not have a quiet place to study at home.
We have also added a "library of things". For a small fee, members can borrow tools, such as drills and ladders, which are expensive to buy and are only used occasionally. The most popular item is a sewing machine.
Of course, books are still important. We hold around forty thousand titles, and about half of the loans are children's books. Our biggest challenge is funding. The council pays most of our costs, but we raise the rest through the café and from donations, and we would like to open on Sundays if we can afford extra staff."""
SET2 = {
    "listening": [
        part("Section 1: Language school enquiry", "1-р хэсэг: Хэлний сургуулийн лавлагаа", [
            ("g", "Surname: ___", ["Wieczorek"], "Spelled W-I-E-C-Z-O-R-E-K."), ("g", "Language: ___", ["Spanish"], "An evening Spanish class."),
            ("g", "Level: ___", ["elementary"], "Probably elementary."), ("g", "Days: Tuesdays and ___", ["Thursdays", "Thursday"], "Tuesdays and Thursdays."),
            ("g", "Time: 7 p.m. to ___ p.m.", ["9", "nine"], "Seven until nine."), ("g", "Room number: ___", ["4", "four"], "Room 4."),
            ("g", "Course length: ___ weeks", ["8", "eight"], "Eight weeks."), ("g", "Fee: £___", ["210", "two hundred and ten"], "Two hundred and ten pounds."),
            ("g", "Textbook costs £___", ["25", "twenty-five", "twenty five"], "Twenty-five pounds."), ("g", "Register before ___ September for 10% off", ["20th", "20", "twentieth", "the twentieth"], "Before the twentieth of September."),
        ], script=S2_LA, minutes=8),
        part("Section 2: How libraries are changing", "2-р хэсэг: Номын сангууд хэрхэн өөрчлөгдөж байна", [
            ("m", "Visitor numbers have risen by about", ["a tenth", "a fifth", "a half"], "B", "About a fifth."),
            ("m", "The homework club is especially popular with", ["teenagers", "parents", "retired people"], "A", "Teenagers without a quiet place to study."),
            ("m", "The most popular item in the library of things is", ["a ladder", "a drill", "a sewing machine"], "C", "The most popular item is a sewing machine."),
            ("m", "About half of the loans are", ["children's books", "novels", "computer manuals"], "A", "About half are children's books."),
            ("m", "The library would like to", ["close earlier", "open on Sundays", "stop the café"], "B", "Open on Sundays if funding allows."),
            ("g", "Computer skills courses are held on ___ mornings", ["Monday", "Mondays"], "Monday mornings."),
            ("g", "The ground floor has a café and a ___ area", ["children's", "childrens", "children"], "A café and a children's area."),
            ("g", "Members pay a small ___ to borrow tools", ["fee"], "For a small fee."),
            ("g", "The library holds about ___ titles", ["40,000", "40000", "forty thousand"], "Around forty thousand."),
            ("g", "The ___ pays most of the costs", ["council"], "The council pays most."),
        ], script=S2_LB, minutes=8),
    ],
    "reading": [
        part("Reading Passage 1: Teenagers and sleep", "Унших эх 1: Өсвөр насныхан ба нойр", [
            ("t", "Teenagers' body clocks tend to shift later during adolescence.", "true", "Paragraph A."),
            ("t", "Most schools start lessons later than nine o'clock.", "false", "Most schools start around eight o'clock."),
            ("t", "Students who slept more had better results in the trial.", "true", "Paragraph C."),
            ("t", "The trial took place in schools in several different countries.", "not given", "The countries are not mentioned."),
            ("m", "What does the writer say about weekend lie-ins?", ["They solve the problem", "They help only a little", "They make sleep worse"], "B", "They cannot fully repay the sleep debt."),
            ("m", "In the trial, delaying the start of school", ["reduced attendance", "increased attendance", "had no effect on attendance"], "B", "Attendance improved."),
            ("m", "The writer's conclusion is that", ["schools should consider later starts", "teenagers need less sleep", "parents should control screens"], "A", "Schools should consider later starts."),
            ("g", "Teenagers produce the sleep hormone ___ later in the evening.", ["melatonin"], "'later release of melatonin'."),
            ("g", "A lack of sleep makes it harder to ___ new information.", ["remember"], "Harder to remember."),
            ("g", "Many teenagers also use ___ late at night.", ["screens"], "Screens late at night."),
        ], passage="""Teenagers and sleep

A. Parents have long complained that teenagers stay up late and are hard to wake in the morning. Researchers now believe that this is not simply laziness. During adolescence the body clock shifts, so that young people release the sleep hormone melatonin later in the evening and naturally wake later in the morning.

B. Unfortunately, most schools start early, often at around eight o'clock. A teenager who falls asleep at midnight and must get up at six receives only about six hours of sleep, whereas experts suggest that people of that age need between eight and ten. Sleep debt builds up during the week, and a long lie-in at the weekend can only partly repay it.

C. To test the effect of school times, one group of schools moved its first lesson to a later hour for a term. Students in these schools slept on average an hour more each night, attended more regularly and reported feeling less tired in lessons. Their test results rose slightly compared with students in schools that had not changed.

D. A lack of sleep affects the brain in several ways. It becomes harder to concentrate and to remember new information, and mood often suffers. Many teenagers make the problem worse by using screens late at night, because the bright light delays the release of melatonin even further.

E. Not everyone supports later starts. Some parents worry about after-school activities and evening jobs, and some teachers say that the school day would simply end later. Nevertheless, the evidence suggests that schools should at least consider the idea, together with sensible advice on evening habits.""", limit="one", what="sentences", minutes=20),
        part("Reading Passage 2: Farming on rooftops", "Унших эх 2: Дээвэр дээрх газар тариалан", [
            ("y", "The writer believes rooftop farms could supply all of a city's food.", "no", "They supply 'only a small part'."),
            ("y", "The writer thinks rooftop farming reduces transport costs.", "yes", "Food travels a very short distance."),
            ("y", "The writer says rooftop farms are cheap to build.", "no", "Expensive: strengthening roofs and irrigation."),
            ("y", "The writer feels schools should grow vegetables on their roofs.", "not given", "Schools are not mentioned."),
            ("m", "Paragraph B is mainly about", ["the benefits for local food supply", "the high cost of start-up", "how plants are watered"], "A", "Fresh food with short transport."),
            ("m", "Paragraph C is mainly about", ["the benefits for local food supply", "the high cost of start-up", "how plants are watered"], "B", "Strengthening roofs and irrigation are costly."),
            ("m", "Paragraph D is mainly about", ["the benefits for local food supply", "the high cost of start-up", "how rooftop farms help buildings"], "C", "Plants cool buildings and absorb rain."),
            ("g", "Rooftop farms often grow salad leaves and ___.", ["herbs"], "'salad leaves and herbs'."),
            ("g", "Plants on a roof help to keep a building ___ in summer.", ["cooler", "cool"], "Keep the building cooler."),
            ("g", "Some farms recycle ___ to water crops.", ["rainwater"], "Recycled rainwater."),
        ], passage="""Farming on rooftops

A. In many large cities, the flat roofs of offices, supermarkets and apartment blocks are wasted space. A growing number of entrepreneurs have started to turn them into farms, growing salad leaves and herbs in shallow beds or in trays of nutrient-rich water.

B. The most obvious advantage is freshness. Vegetables picked in the morning can be sold in a nearby shop by lunchtime, so the food travels only a very short distance and needs little packaging or refrigeration. Customers also enjoy knowing where their food comes from, and some farms invite local people to help with the harvest.

C. However, the idea is not without difficulties. Many older buildings cannot carry the weight of soil and water without expensive strengthening work, and an irrigation system must be installed. Because of these start-up costs, rooftop farms rarely make a profit in their first few years, and they can supply only a small part of a city's food.

D. There are other benefits for the buildings themselves. A layer of plants keeps the rooms below cooler in summer and warmer in winter, so energy bills fall. The plants also absorb rainwater, reducing the amount that rushes into drains during storms, and several farms recycle rainwater to water their crops.

E. Taken together, these points suggest that rooftop farming will not replace traditional agriculture. It can, however, make a useful contribution, especially if cities offer support to the first few projects.""", limit="one", what="sentences", minutes=20),
    ],
    "writing": [
        writing_part(1, "The table shows the percentage of households in three countries that owned certain devices in 2010 and 2020. Summarise the information by selecting and reporting the main features, and make comparisons where relevant.",
                     "Country   Device         2010   2020\nA         Smartphone       20     90\nA         Computer         60     70\nB         Smartphone       10     75\nB         Computer         35     55\nC         Smartphone       30     95\nC         Computer         70     65"),
        writing_part(2, "Air pollution in many cities is getting worse. What are the main causes, and what can governments and individuals do about it?"),
    ],
    "speaking": speaking_parts(
        ["Do you like travelling? Why or why not?", "What do you usually do at the weekend?", "Is there a place in your country that you would recommend to visitors?", "How do you usually keep in touch with friends?"],
        "Describe a place you visited that you really enjoyed.\nYou should say: where it was, when you went, what you did there, and explain why you enjoyed it.",
        ["What are the advantages and disadvantages of tourism for a local community?", "Why do some people prefer to travel alone?", "Do you think people will travel more or less in the future? Why?"]),
}
TESTS = [make_test(n, sk, parts) for n, S in ((1, SET1), (2, SET2)) for sk, parts in S.items()]
