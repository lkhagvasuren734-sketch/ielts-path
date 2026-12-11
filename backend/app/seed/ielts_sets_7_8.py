"""IELTS practice sets 7 and 8 (original texts)."""
from app.seed.ielts_sets_lib import make_test, part, speaking_parts, writing_part

# ---------------- SET 7 ----------------
S7_LA = """Assistant: Good afternoon, Riverside Library.
Caller: Hello. I saw a poster about a writing workshop, and I'd like to book a place.
Assistant: Certainly. What's your name?
Caller: Beatriz Santos. S, A, N, T, O, S.
Assistant: Thank you. The workshop is run by a local author called Mark Ellis. It's on Saturday the nineteenth of March.
Caller: What time does it start?
Assistant: At ten thirty, and it finishes at four, with an hour for lunch.
Caller: Do I need to bring lunch?
Assistant: There's a café in the library, or you can bring sandwiches. Tea and coffee are provided.
Caller: How much is it?
Assistant: Eighteen pounds, or twelve for library members.
Caller: I'm a member. My card number is 5 5 0 7 1.
Assistant: Thank you. What's your telephone number?
Caller: 07852 330 914.
Assistant: And what kind of writing are you interested in?
Caller: Short stories, mostly. I've written two but never shown them to anyone.
Assistant: That's fine. Everyone reads a short piece aloud, but it's optional."""
S7_LB = """Careers adviser: Good morning. I'd like to talk to you today about working abroad, which many graduates consider at some point.
The most important step is to be realistic about why you want to go. Some people want adventure, some want higher pay, and others want to improve their language skills. Each reason points towards different countries and types of job.
Next, you need to check the legal requirements. Nearly every country requires a work visa, and the process can take several months. Many employers will help with the paperwork if they have invited you, but you should never travel before the visa is approved.
Then comes language. Even if your work is in English, daily life will be easier if you can speak the local language. I recommend starting lessons at least six months before you leave.
Finances are another concern. You will probably need savings equal to two months of living costs, since your first salary may arrive late. It is also sensible to find out whether your health insurance will still cover you.
Finally, think about coming home. Employers value international experience, but you should keep in touch with your contacts here so that your career can continue when you return."""
SET7 = {
    "listening": [
        part("Section 1: Writing workshop booking", "1-р хэсэг: Бичих семинарт бүртгүүлэх", [
            ("g", "Surname: ___", ["Santos"], "S-A-N-T-O-S."), ("g", "Workshop leader: Mark ___", ["Ellis"], "Mark Ellis."),
            ("g", "Date: Saturday ___ March", ["19th", "19", "nineteenth", "the nineteenth"], "The nineteenth of March."), ("g", "Start time: ___", ["10.30", "10:30", "ten thirty", "half past ten"], "Ten thirty."),
            ("g", "Finish time: ___ p.m.", ["4", "four", "4.00", "4:00"], "Finishes at four."), ("g", "Lunch break: ___ hour", ["1", "one"], "An hour for lunch."),
            ("g", "Price for members: £___", ["12", "twelve"], "Twelve for members."), ("g", "Library card number: ___", ["55071"], "5 5 0 7 1."),
            ("g", "Telephone: 07852 330 ___", ["914"], "330 914."), ("g", "Type of writing: short ___", ["stories", "story"], "Short stories."),
        ], script=S7_LA, minutes=8),
        part("Section 2: Working abroad", "2-р хэсэг: Гадаадад ажиллах", [
            ("m", "The first step is to", ["buy a ticket", "be realistic about your reasons", "learn a language"], "B", "Be realistic about why you want to go."),
            ("m", "Applying for a work visa can take", ["a few days", "several months", "one year"], "B", "Several months."),
            ("m", "You should start language lessons", ["a month before leaving", "six months before leaving", "after arriving"], "B", "At least six months before."),
            ("m", "Savings should cover about", ["one month", "two months", "six months"], "B", "Two months of living costs."),
            ("m", "On returning home, it helps to", ["stay in touch with contacts", "change career", "avoid former colleagues"], "A", "Keep in touch with contacts."),
            ("g", "Different reasons point towards different countries and types of ___", ["job", "jobs"], "Types of job."),
            ("g", "Never travel before the ___ is approved", ["visa"], "Visa."),
            ("g", "Daily life is easier if you speak the ___ language", ["local"], "Local language."),
            ("g", "Your first ___ may arrive late", ["salary"], "First salary."),
            ("g", "Check whether your health ___ still covers you", ["insurance"], "Health insurance."),
        ], script=S7_LB, minutes=8),
    ],
    "reading": [
        part("Reading Passage 1: The world's freshwater", "Унших эх 1: Дэлхийн цэнгэг ус", [
            ("t", "Most of the Earth's water is salty.", "true", "Paragraph A."),
            ("t", "Rivers and lakes hold most of the world's freshwater.", "false", "Mostly frozen in ice and glaciers."),
            ("t", "Agriculture uses more freshwater than households.", "true", "Paragraph C."),
            ("t", "Leaking pipes waste water in many cities.", "true", "Paragraph D."),
            ("t", "Desalination is cheaper than all other methods.", "not given", "Cost not compared with all methods."),
            ("m", "Paragraph B is mainly about", ["where freshwater is found", "how rain forms", "water laws"], "A", "Where freshwater is found."),
            ("m", "Paragraph C is mainly about", ["farming and water use", "bottled water", "the water cycle"], "A", "Agriculture uses a large share."),
            ("m", "What is the writer's main suggestion?", ["to use water more efficiently", "to build more dams", "to stop farming"], "A", "Efficiency."),
            ("g", "Only about three per cent of water on Earth is ___.", ["fresh", "freshwater"], "Fresh."),
            ("g", "Drip ___ delivers water directly to plant roots.", ["irrigation"], "Drip irrigation."),
        ], passage="""The world's freshwater

A. Water covers most of our planet, but almost all of it is salty. Only about three per cent is fresh, and the rest is found in the oceans, which people cannot drink or use to grow crops without costly treatment.

B. Most of the world's freshwater is not easy to reach. Roughly two thirds is frozen in ice caps and glaciers, and much of the rest lies deep underground. Rivers and lakes hold only a tiny fraction, yet they supply the water that most people actually use.

C. Agriculture is the greatest user, taking around seventy per cent of the water that people withdraw. Industry and households use the remainder. As populations grow and diets change, the demand for food, and therefore for water, continues to rise.

D. Waste is a serious problem. In many cities, a large proportion of the water in the pipes leaks away before it reaches a tap, and traditional irrigation allows much of the water to evaporate. Newer methods, such as drip irrigation, deliver water directly to the roots of plants and can reduce use by half.

E. Some countries are turning to desalination, which removes salt from seawater, but it needs large amounts of energy. The writer concludes that the most practical solution for most regions is to use the water we already have more efficiently.""", limit="one", what="sentences", minutes=20),
        part("Reading Passage 2: Why museums matter", "Унших эх 2: Музей яагаад чухал вэ", [
            ("y", "The writer believes museums are only for tourists.", "no", "They serve local people too."),
            ("y", "The writer thinks free entry increases the number of visitors.", "yes", "Visits rose after free entry."),
            ("y", "The writer says digital exhibitions will replace real museums.", "no", "They complement them."),
            ("y", "The writer thinks museums should have more cafés.", "not given", "Not mentioned."),
            ("m", "Paragraph B is mainly about", ["education for schools", "building design", "ticket prices"], "A", "School visits."),
            ("m", "Paragraph C reports that after entry became free", ["visits rose", "visits fell", "nothing changed"], "A", "Visits rose."),
            ("m", "Online collections", ["let people see objects from home", "make visits unnecessary", "are too expensive"], "A", "See from home."),
            ("g", "Objects in a museum help children understand ___ events.", ["historical", "history"], "Historical."),
            ("g", "Many museums rely on ___ from the public.", ["donations"], "Donations."),
            ("g", "Digital tools should ___ real visits.", ["complement", "support"], "Complement."),
        ], passage="""Why museums matter

A. Museums are sometimes described as places for tourists, but many of their visitors live nearby. People return to the same galleries throughout their lives, seeing something new each time, and an exhibition can become a place to meet friends or to think quietly.

B. Museums also play a major role in education. When children see real objects, such as a tool used a century ago, they find it easier to understand historical events than from a textbook alone. Many museums run workshops for schools and prepare materials for teachers.

C. Money is a concern. Some museums charge for entry, which may discourage families, while others have decided to open their doors free of charge. After one large museum abolished its fee, the number of visits rose significantly, and most of the new visitors came from the surrounding districts. The museum still relies on donations and on income from its shop to cover costs.

D. Technology has opened new possibilities. Online collections allow people to look at thousands of objects from their own homes, and virtual tours reach those who live far away. Some critics fear that this will empty the real galleries, but the evidence suggests that people who enjoy an object online are more likely to want to see it in person.

E. Overall, the writer argues that digital tools should complement real visits rather than replace them, and that governments should continue to support museums as places where communities share their past.""", limit="one", what="sentences", minutes=20),
    ],
    "writing": [
        writing_part(1, "The table shows the proportion of electricity produced from different sources in one country in 2000 and 2020 (%). Summarise the information by selecting and reporting the main features, and make comparisons where relevant.",
                     "Source        2000   2020\nCoal            45     20\nGas             25     30\nNuclear         18     15\nRenewables       8     33\nOil              4      2"),
        writing_part(2, "Some people think that governments should spend money on the arts, such as museums and theatres, while others believe the money should be spent on public services such as hospitals and schools. Discuss both views and give your own opinion."),
    ],
    "speaking": speaking_parts(
        ["What kind of work or study do you do?", "What do you enjoy most about it?", "Do you prefer to work alone or in a team?", "What would be your dream job?"],
        "Describe a job that you would like to do in the future.\nYou should say: what the job is, what skills are needed, why you would like it, and explain how you would prepare for it.",
        ["How have jobs changed in the last fifty years?", "Do you think people should change careers during their lives?", "What makes a person successful at work?"]),
}

# ---------------- SET 8 ----------------
S8_LA = """Clerk: Good morning, Greenfield Tours.
Caller: Hello. I'd like to book a day trip to the mountains.
Clerk: Certainly. What's your name?
Caller: Oliver Mensah. M, E, N, S, A, H.
Clerk: And how many people are in your group?
Caller: Six adults and two children.
Clerk: We have a trip on the eighth of June. The coach leaves from the bus station at seven forty-five in the morning.
Caller: Where do we go?
Clerk: First to Lake Sora, where there is a short walk of about three kilometres. Then lunch at a mountain hut, and in the afternoon a visit to a traditional cheese factory.
Caller: What is the price?
Clerk: Forty-five pounds per adult and twenty-five for each child, including lunch.
Caller: Do the children need anything special?
Clerk: Just comfortable shoes and a raincoat. The weather can change quickly.
Caller: What time do we get back?
Clerk: About six in the evening.
Caller: Can I pay by card?
Clerk: Yes, and we need a deposit of one hundred pounds today."""
S8_LB = """Professor: Good afternoon. Today's lecture is about bilingual children, and some of the things research has taught us.
A common belief used to be that learning two languages confuses a child and delays speech. We now know that this is a myth. Bilingual children may start speaking a few weeks later in one of their languages, but by school age they usually catch up completely.
In fact, research suggests that there are advantages. Bilingual children often become good at switching attention between tasks, because they are used to choosing which language to use. Some studies also report that they are better at noticing how language works, for instance spotting that a sentence is ungrammatical.
What helps most is regular contact. A child who hears a language only at weekends will learn it more slowly than one who hears it every day. Parents are often advised to follow the "one person, one language" approach, in which each parent speaks a different language to the child.
Finally, a word about motivation. Children keep a language alive if they have a reason to use it, such as talking to grandparents or reading books they love. Pressure, on the other hand, can make them reluctant to speak."""
SET8 = {
    "listening": [
        part("Section 1: Booking a mountain trip", "1-р хэсэг: Уулын аялал захиалах", [
            ("g", "Surname: ___", ["Mensah"], "M-E-N-S-A-H."), ("g", "Number of adults: ___", ["6", "six"], "Six adults."),
            ("g", "Number of children: ___", ["2", "two"], "Two children."), ("g", "Date: ___ June", ["8th", "8", "eighth", "the eighth"], "The eighth of June."),
            ("g", "Coach leaves at ___ a.m.", ["7.45", "7:45", "seven forty-five", "seven forty five", "quarter to eight"], "Seven forty-five."), ("g", "First stop: Lake ___", ["Sora"], "Lake Sora."),
            ("g", "Length of walk: ___ kilometres", ["3", "three"], "About three kilometres."), ("g", "Afternoon: a ___ factory", ["cheese"], "A traditional cheese factory."),
            ("g", "Price per child: £___", ["25", "twenty-five", "twenty five"], "Twenty-five."), ("g", "Deposit: £___", ["100", "one hundred", "a hundred"], "One hundred pounds."),
        ], script=S8_LA, minutes=8),
        part("Section 2: Bilingual children", "2-р хэсэг: Хоёр хэлтэй хүүхдүүд", [
            ("m", "The belief that two languages confuse a child is", ["true", "a myth", "partly true"], "B", "It is a myth."),
            ("m", "By school age bilingual children usually", ["fall behind", "catch up completely", "stop using one language"], "B", "Catch up completely."),
            ("m", "Bilingual children are often good at", ["switching attention", "drawing", "counting"], "A", "Switching attention between tasks."),
            ("m", "Which is most helpful for learning a language?", ["regular contact", "expensive books", "weekend lessons only"], "A", "Regular contact."),
            ("m", "Pressure on children can make them", ["more confident", "reluctant to speak", "learn faster"], "B", "Reluctant to speak."),
            ("g", "Bilingual children may start speaking a few ___ later", ["weeks"], "A few weeks."),
            ("g", "They may notice a sentence is ___", ["ungrammatical"], "Ungrammatical."),
            ("g", "A child who hears a language only at ___ learns it more slowly", ["weekends", "weekend"], "Only at weekends."),
            ("g", "In the 'one person, one language' approach, each ___ speaks a different language", ["parent"], "Each parent."),
            ("g", "Children use a language if they have a ___ to use it", ["reason"], "A reason."),
        ], script=S8_LB, minutes=8),
    ],
    "reading": [
        part("Reading Passage 1: Forests and carbon", "Унших эх 1: Ой ба нүүрстөрөгч", [
            ("t", "Trees take carbon dioxide from the air.", "true", "Paragraph A."),
            ("t", "Young forests store more carbon than mature forests.", "false", "Old forests store more."),
            ("t", "Forest fires release stored carbon.", "true", "Paragraph C."),
            ("t", "Planting trees alone will solve climate change.", "false", "Not enough on its own."),
            ("t", "Tropical forests grow faster than northern forests.", "not given", "No comparison of growth speed."),
            ("m", "Paragraph B is mainly about", ["how trees store carbon", "types of wood", "forest animals"], "A", "Storage in trunks and soil."),
            ("m", "Paragraph D suggests that", ["protecting old forests is valuable", "old forests are useless", "forests should be cut"], "A", "Protecting old forests."),
            ("m", "The writer's conclusion is that", ["trees help, but emissions must fall", "forests cannot help", "emissions do not matter"], "A", "Both are needed."),
            ("g", "Carbon is stored in trunks, branches and the ___.", ["soil"], "Soil."),
            ("g", "Burning forests releases carbon back into the ___.", ["atmosphere", "air"], "Atmosphere."),
        ], passage="""Forests and carbon

A. Trees take in carbon dioxide from the air as they grow, and use the carbon to build wood, leaves and roots. For this reason forests are often described as the lungs of the planet, and many governments have promised to plant millions of new trees.

B. The carbon is stored in several places: in trunks and branches, in the roots, and in the soil beneath the trees. A mature forest therefore holds an enormous amount of carbon, and, contrary to what many people expect, old forests continue to store more as they grow older than young plantations do.

C. When a forest is cut or burned, however, much of this carbon returns to the atmosphere. In recent years, large fires have released as much carbon in a few weeks as some countries produce in a year, which has made scientists worry about forests becoming sources of carbon rather than stores.

D. Because of this, experts argue that protecting existing forests is at least as valuable as planting new ones. A newly planted tree takes decades to store the same amount as an old one, and a monoculture plantation supports far less wildlife.

E. The writer concludes that forests are an important part of the solution, but not the whole of it. Trees can help, but the most important step is to reduce the amount of carbon that humans release in the first place.""", limit="one", what="sentences", minutes=20),
        part("Reading Passage 2: Robots in the factory", "Унших эх 2: Үйлдвэрийн роботууд", [
            ("y", "The writer believes robots will eventually replace all factory workers.", "no", "Workers will change roles."),
            ("y", "The writer thinks robots improve safety.", "yes", "They do dangerous jobs."),
            ("y", "The writer claims that robots are cheaper than workers in every country.", "not given", "Not stated."),
            ("y", "The writer says retraining workers is important.", "yes", "Paragraph E."),
            ("m", "Paragraph B is mainly about", ["what robots do well", "robots in homes", "robot prices"], "A", "Repetitive, precise tasks."),
            ("m", "Paragraph C suggests that robots", ["can create new kinds of jobs", "are unreliable", "need no maintenance"], "A", "Programmers and technicians."),
            ("m", "The writer's attitude to automation is", ["balanced", "very negative", "uninterested"], "A", "Balanced."),
            ("g", "Robots are good at repetitive and ___ tasks.", ["precise", "heavy"], "Precise."),
            ("g", "New jobs include ___ and technicians.", ["programmers"], "Programmers."),
            ("g", "Governments should support ___ for workers.", ["retraining", "training"], "Retraining."),
        ], passage="""Robots in the factory

A. Visit a modern car factory and you will see rows of robot arms welding, painting and lifting with a speed and accuracy that no human could match. Many people fear that these machines will soon leave factories without workers, but the picture is more complicated.

B. Robots are best at tasks that are repetitive, heavy or precise. They do not get tired or bored, and they can work in conditions that would be dangerous for people, such as extreme heat or toxic fumes. As a result, injuries in factories that use robots have fallen noticeably.

C. At the same time, the machines have created new kinds of work. Someone has to design the robots, programme them and keep them running, so factories now employ programmers and technicians as well as assembly workers. Some studies suggest that regions with more robots have also seen growth in jobs that did not exist before.

D. That does not mean the change is painless. Tasks that used to be done by hand disappear, and the people who did them may not have the skills for the new jobs. Older workers in particular may find it hard to start again.

E. The writer argues that the answer is neither to ban robots nor to ignore the problem. Governments and companies should invest in retraining so that workers can move into the new roles. Used wisely, automation can make factories safer and more productive while keeping people at the centre of the process.""", limit="one", what="sentences", minutes=20),
    ],
    "writing": [
        writing_part(1, "The table shows the number of students (in thousands) enrolled in four subject areas at a university in 2010 and 2020. Summarise the information by selecting and reporting the main features, and make comparisons where relevant.",
                     "Subject          2010   2020\nEngineering        12     16\nBusiness           18     15\nHealth sciences     9     17\nHumanities         14      8"),
        writing_part(2, "In many countries, more people are living alone than ever before. Why is this happening? Is it a positive or negative development?"),
    ],
    "speaking": speaking_parts(
        ["How do you usually spend your weekends?", "Do you like to try new foods?", "What was your favourite subject at school?", "Do you enjoy getting up early?"],
        "Describe an occasion when you had to wait for something.\nYou should say: what you were waiting for, where you were, how long you waited, and explain how you felt about waiting.",
        ["Are people today less patient than in the past?", "Why do some people dislike waiting more than others?", "How could technology reduce waiting times in public services?"]),
}
TESTS = [make_test(n, sk, parts) for n, S in ((7, SET7), (8, SET8)) for sk, parts in S.items()]
