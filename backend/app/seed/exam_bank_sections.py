"""Independent skill sections of the level-up exams (own text): speaking for every level, and the reading, listening and writing
parts that the exams did not have yet (A1, A2 all three; B1-C2 reading). Exam versions rotate through the lists."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

# Speaking: per level a list of sets; each set = (part 1 question, part 1 question, long-turn prompt). min words per answer: (short, long)
SPEAKING_WORDS = {"A0": (12, 25), "A1": (15, 30), "A2": (20, 45), "B1": (30, 80), "B2": (40, 120), "C1": (50, 160), "C2": (60, 200)}
SPEAKING = {
"A0": [("What is your name and where do you live?", "Who is in your family?", "Describe your day: what do you do in the morning, the afternoon and the evening?"),
       ("What food do you like?", "What can you do well?", "Describe your best friend: what does he or she look like and what do you do together?"),
       ("What is the weather like today?", "What do you do at the weekend?", "Describe your home: where is it and what rooms are there?")],
"A1": [("Tell me about your job or your studies.", "What do you usually do in the evening?", "Describe a day last week. Where did you go and what did you do?"),
       ("What is your favourite season and why?", "How do you get to work or school?", "Describe your town: what is there and what do you like about it?"),
       ("What do you eat for breakfast?", "Who do you spend most time with?", "Tell me about your plans for the next holiday.")],
"A2": [("What do you like to do when you have a free afternoon?", "How often do you use a phone or computer, and for what?", "Describe a holiday or trip you remember. Say where you went, who with and what happened."),
       ("What was your last birthday like?", "What are you going to do next weekend?", "Describe a person who helps you. Say who they are and why they are important to you."),
       ("What kind of films do you like?", "What was the best meal you have had?", "Tell me about a problem you had and how you solved it.")],
"B1": [("What do you like about the place where you live?", "How has your daily life changed in the last few years?", "Describe a skill you would like to learn. Say what it is, why you want it and how you could learn it."),
       ("Do you prefer to study alone or with other people?", "What do you do to stay healthy?", "Describe an event you went to. Say what it was, who was there and why you remember it."),
       ("How do you usually spend public holidays?", "Is it better to live in a city or in the countryside?", "Describe something you bought recently. Say what it was, why you bought it and whether you are happy with it.")],
"B2": [("How important is it to keep traditions alive?", "Do you think people read less than they used to?", "Describe a time when you had to make a difficult decision. Explain what the choice was, what you decided and what you learnt from it."),
       ("What are the advantages of working in a team?", "How has technology changed the way people shop?", "Describe a place that has changed a lot. Say what it was like before, what is different now and whether you think the changes are good."),
       ("Should schools teach more practical skills?", "Is it better to save money or to enjoy it now?", "Describe a piece of advice you were given. Say who gave it, whether you followed it and what the result was.")],
"C1": [("To what extent should governments encourage people to live more sustainably?", "Is public opinion shaped more by the media or by personal experience?", "Describe a debate in which you took part or which you followed closely. Explain the positions, evaluate the strongest argument and say whether your view changed."),
       ("How far is success a matter of effort rather than circumstance?", "Do social media make public discussion better or worse?", "Describe an organisation or project that has had a real effect on a community. Assess its achievements and its limitations."),
       ("Is it reasonable to expect people to work until they are seventy?", "How should a society balance privacy and security?", "Describe a decision made by an institution that you disagreed with. Explain the reasoning behind it and argue for an alternative.")],
"C2": [("What, if anything, do we owe to future generations?", "Can a language be preserved without the people who speak it?", "Take a widely held belief that you think is only partly true. Set out why people hold it, where it breaks down and what a more accurate view would be."),
       ("Is expertise being devalued, and does it matter?", "How far can statistics be trusted to describe human lives?", "Discuss a development, such as automation or migration, whose consequences are contested. Weigh the main interpretations and reach a considered position."),
       ("Does art have to be useful to be valuable?", "Is a shared culture necessary for a stable society?", "Reflect on an idea that changed how you see the world. Explain how you encountered it, what resisted it and what you now think.")],
}

# Reading and listening for A1 and A2 (reading also B1-C2). Reading: (title, title_mn, passage, questions). Listening: (title, title_mn, script, questions).
READING = {
"A1": [("my town", "миний хот",
        "I live in a small town called New York. It has a market, a school, a hospital and two parks. My house is near the market. Every morning I walk to work. "
        "I work in a shop that sells shoes. The shop opens at nine and closes at six. On Saturdays I play basketball in the park with my friends. On Sundays I visit my aunt.",
        [M("Where does the writer work?", ["in a school", "in a shoe shop", "in a hospital"], "in a shoe shop"), M("When does the shop close?", ["at nine", "at six", "at twelve"], "at six"),
         M("What does the writer do on Saturdays?", ["plays basketball", "visits an aunt", "goes to work"], "plays basketball"), TF("The writer drives to work.", "False"),
         G("The writer's house is near the ___.", ["market"])]),
       ("a message from a friend", "найзын захидал",
        "Hi Sara! I'm in Seoul now. It's hot and sunny, so I wear a T-shirt every day. The food is great. Yesterday I ate noodles and kimchi in a small restaurant. "
        "Today I'm going to visit a museum with my cousin. We are going to meet at ten o'clock. Tomorrow I'm flying home. See you on Friday! Love, Dani",
        [M("What is the weather like in Seoul?", ["cold and rainy", "hot and sunny", "windy"], "hot and sunny"), M("What did Dani eat yesterday?", ["noodles and kimchi", "pizza", "rice and fish"], "noodles and kimchi"),
         M("Who will Dani visit the museum with?", ["a friend", "a cousin", "Sara"], "a cousin"), TF("Dani is flying home tomorrow.", "True"),
         G("Dani will see Sara on ___.", ["Friday"])])],
"A2": [("a new bike", "шинэ дугуй",
        "Last month I decided to buy a bike because the bus to my office is always late and expensive. I looked at several shops and websites. A blue bike in a shop on Peace Avenue cost 450,000 tugrik, "
        "which was too much, but a second-hand one from a neighbour cost only 200,000. It is old, but it works well, and I added a new light and a lock. Now I cycle to work in twenty minutes. "
        "I have saved money and I feel healthier, although cycling is difficult when it rains.",
        [M("Why did the writer want a bike?", ["The bus was unreliable and costly.", "A friend gave advice.", "The office is close."], "The bus was unreliable and costly."),
         M("Where did the writer buy the bike?", ["in a shop on Peace Avenue", "from a neighbour", "on a website"], "from a neighbour"), G("The bike cost ___ tugrik.", ["200,000", "200000", "200 000"]),
         TF("The writer bought a new light.", "True"), M("What is difficult about cycling?", ["the lock", "rain", "the distance"], "rain")]),
       ("a volunteer weekend", "сайн дурын амралтын өдрүүд",
        "Every second Saturday, a group of students cleans the river bank in our town. They start at eight o'clock and work for three hours. The city council gives them bags and gloves, and a local cafe provides free tea. "
        "Last time, sixty people came, which is the largest group so far. They collected almost two hundred bags of rubbish. The organiser, Sarah, says that anybody can join, even children, "
        "but they must come with an adult. The next clean-up will be on the 14th.",
        [M("How often do the students clean the river bank?", ["every Saturday", "every second Saturday", "every month"], "every second Saturday"), M("Who gives the volunteers tea?", ["the council", "a cafe", "Sarah"], "a cafe"),
         G("Sixty people came ___ time.", ["last"]), TF("Children can join without an adult.", "False"), M("When is the next clean-up?", ["on the 4th", "on the 14th", "on the 24th"], "on the 14th")])],
"B1": [("a town festival", "хотын баяр",
        "The town of Sydney is preparing for its annual winter festival, which attracts visitors from all over the region. This year there will be an ice-sculpture competition, a market selling local crafts and, for the first time, a concert "
        "in the main square. Organisers expect around 5,000 people, 1,000 more than last year, so the council has asked residents to leave their cars at home and use the free shuttle buses. Some shopkeepers are worried that the road closures "
        "will reduce their sales, but the mayor insists that the extra visitors will bring more money than the closures cost.",
        [M("What is new at this year's festival?", ["an ice-sculpture competition", "a concert in the square", "a craft market"], "a concert in the square"), M("Why are residents asked to leave their cars at home?", ["There are too many visitors.", "The roads will be closed to make space for the market.", "The shuttle buses are free."], "There are too many visitors."),
         G("Organisers expect ___ people.", ["5,000", "5000", "5 000"]), TF("All shopkeepers support the road closures.", "False"), M("What does the mayor believe?", ["The closures will harm business.", "The visitors will bring more money than the closures cost.", "The festival is too large."], "The visitors will bring more money than the closures cost.")]),
       ("sleep and study", "нойр ба суралцах",
        "Many students believe that staying up late to study is the best way to prepare for an exam. However, research at a university in Seoul suggests the opposite. Students who slept for at least seven hours performed, on average, "
        "ten per cent better than those who slept for five hours or less, even when the second group had studied for longer. Researchers explain that sleep helps the brain store what we have learned. "
        "They recommend short study sessions during the day and a regular bedtime, rather than a last-minute effort the night before.",
        [M("What did the research find?", ["Late-night study gives the best results.", "Students who slept more did better.", "Sleep has no effect on exams."], "Students who slept more did better."), G("Students who slept seven hours scored about ___ per cent better.", ["ten", "10"]),
         TF("The students who slept less had studied for a shorter time.", "False"), M("What do researchers say sleep does?", ["It helps the brain keep information.", "It makes study sessions longer.", "It reduces stress only."], "It helps the brain keep information."),
         M("What do they recommend?", ["studying all night", "short sessions and a regular bedtime", "not studying the day before"], "short sessions and a regular bedtime")])],
"B2": [("remote work", "зайнаас ажиллах",
        "Since the pandemic, remote work has moved from an exception to a mainstream arrangement for many office employees. Supporters point to savings on commuting, greater flexibility and, in some surveys, higher productivity. "
        "Critics, however, argue that these gains are unevenly distributed: employees with spacious homes and reliable internet benefit, while younger workers who rely on informal mentoring lose out. "
        "Several companies have therefore adopted a hybrid model, requiring staff to attend the office on fixed days. Whether this compromise preserves the advantages of both approaches or merely combines their drawbacks is still debated.",
        [M("What do critics say about the benefits of remote work?", ["They are shared unequally.", "They do not exist.", "They only affect managers."], "They are shared unequally."), M("Who may lose out, according to the text?", ["parents", "younger workers who need informal guidance", "managers"], "younger workers who need informal guidance"),
         G("Some companies have adopted a ___ model.", ["hybrid"]), TF("The writer is certain that the hybrid model works well.", "False"), M("Which phrase best describes the writer's attitude to hybrid working?", ["cautious", "enthusiastic", "dismissive"], "cautious")]),
       ("the return of local shops", "орон нутгийн дэлгүүрүүд",
        "For two decades, small independent shops struggled against supermarkets and online retailers. Recently, however, some town centres have seen a modest revival. Analysts attribute this partly to consumers who value personal service and "
        "locally made goods, and partly to councils that have cut business rates for small premises. Yet the recovery is fragile. Rents remain high, and many owners admit that without regular customers who shop deliberately rather than "
        "casually, they could not survive. The trend, therefore, depends less on policy than on the habits of ordinary shoppers.",
        [M("What have some town centres experienced recently?", ["a small recovery in independent shops", "the closure of all supermarkets", "lower rents"], "a small recovery in independent shops"), M("What have some councils done?", ["raised business rates", "reduced business rates for small premises", "built new supermarkets"], "reduced business rates for small premises"),
         TF("The writer believes the recovery is secure.", "False"), G("The recovery depends on the ___ of shoppers.", ["habits"]), M("What do shop owners say they need?", ["more advertising", "deliberate, regular customers", "larger premises"], "deliberate, regular customers")])],
"C1": [("the value of boredom", "уйтгарын үнэ цэн",
        "In an age of constant stimulation, boredom has acquired a bad reputation, yet psychologists increasingly argue that it serves a purpose. When attention is not occupied by an external task, the mind turns inward, "
        "making connections between memories and ideas that would otherwise go unnoticed. Experiments suggest that participants who performed a tedious task before a creative one produced more original solutions than those who did not. "
        "This does not mean that boredom is pleasant, nor that it benefits everyone equally; chronic boredom is associated with poor well-being. The more modest claim is that we may be wrong to eliminate every idle moment with a screen.",
        [M("What do psychologists increasingly argue about boredom?", ["It has a useful function.", "It is always harmful.", "It is rare today."], "It has a useful function."), M("What did the experiments suggest?", ["Dull tasks can improve later creativity.", "Creative tasks reduce boredom.", "Original solutions are rare."], "Dull tasks can improve later creativity."),
         TF("The writer claims that boredom is pleasant.", "False"), M("What is the writer's 'modest claim'?", ["Screens should be banned.", "Filling every idle moment may be a mistake.", "Boredom improves well-being."], "Filling every idle moment may be a mistake."), G("Chronic boredom is linked with poor ___.", ["well-being", "wellbeing", "well being"])]),
       ("auditing algorithms", "алгоритмын аудит",
        "As automated systems increasingly inform decisions about loans, hiring and sentencing, calls for independent audits have grown louder. Proponents contend that scrutiny is the only way to detect bias that developers, "
        "often unintentionally, build into their models. Opponents counter that detailed audits could expose commercial secrets and, paradoxically, allow bad actors to manipulate the systems. A middle course, favoured by several regulators, "
        "is to require firms to document their data and testing methods, so that credible reviewers can assess outcomes without access to the code itself. Whether such documentation will prove sufficiently rigorous remains an open question.",
        [M("Why do proponents want audits?", ["to find bias built into models", "to speed up decisions", "to reduce costs"], "to find bias built into models"), M("What do opponents fear?", ["Audits will expose secrets and enable manipulation.", "Audits are too slow.", "Audits lack reviewers."], "Audits will expose secrets and enable manipulation."),
         TF("The middle course gives reviewers full access to the code.", "False"), G("Firms would document their data and ___ methods.", ["testing"]), M("What is the writer's conclusion?", ["Documentation will certainly work.", "It is not yet clear that documentation is rigorous enough.", "Audits should be banned."], "It is not yet clear that documentation is rigorous enough.")])],
"C2": [("the limits of explanation", "тайлбарын хязгаар",
        "There is a persistent temptation to treat a single cause as the explanation of a complex event, as though history were a detective story with one culprit. Yet most outcomes of interest, from financial crises to the decline of a language, "
        "emerge from interacting factors whose individual contributions cannot be neatly separated. The appeal of the single cause lies less in its accuracy than in its narrative economy: it offers a clear agent, a moral, and a remedy. "
        "To resist it is not to embrace relativism; it is to accept that a good explanation may be partial, probabilistic and unsatisfying, and to prefer that to a satisfying account that cannot be defended.",
        [M("What does the writer suggest about single-cause explanations?", ["They are attractive but often inaccurate.", "They are usually correct.", "They are rare."], "They are attractive but often inaccurate."), M("According to the writer, why do single causes appeal?", ["They are statistically proven.", "They give a clear and economical story.", "They reflect expert opinion."], "They give a clear and economical story."),
         TF("The writer says that resisting single causes means that all explanations are equal.", "False"), M("What kind of explanation does the writer prefer?", ["a defensible one, even if partial", "a short one", "a moral one"], "a defensible one, even if partial"), G("A good explanation may be partial, probabilistic and ___.", ["unsatisfying"])]),
       ("translation and loss", "орчуулга ба алдагдал",
        "It is a commonplace that something is always lost in translation, but the claim deserves more scrutiny than it usually receives. What is lost is rarely meaning in the narrow sense; competent translators can usually convey what is said. "
        "More elusive are the associations that words carry for native readers: a register, a rhythm, an echo of earlier texts. Translators therefore make constant, often invisible, choices about what to preserve, and no choice is neutral. "
        "That a translation can also gain, by clarifying what the original left implicit, is a possibility that the familiar lament tends to overlook.",
        [M("What is rarely lost in translation, according to the writer?", ["narrow meaning", "register and rhythm", "associations"], "narrow meaning"), M("What does the writer say translators do?", ["avoid choices", "make unavoidable, non-neutral choices", "copy the original exactly"], "make unavoidable, non-neutral choices"),
         TF("The writer thinks translation can never improve on an original.", "False"), M("What does the 'familiar lament' overlook?", ["that translations may add clarity", "that translators are paid badly", "that originals are too long"], "that translations may add clarity"), G("The associations of words include register, rhythm and ___ of earlier texts.", ["echo", "an echo", "echoes"])])],
}

LISTENING = {
"A1": [("at the bus station", "автобусны буудал дээр",
        "Man: Excuse me. Which bus goes to the museum? Woman: Take number twelve. It stops there. Man: How often does it come? Woman: Every ten minutes. Man: How much is a ticket? Woman: It's one thousand five hundred tugrik. "
        "Man: And where can I buy it? Woman: You can buy it from the driver. Man: Thank you very much. Woman: You're welcome. The next bus is at ten past three.",
        [M("Which bus goes to the museum?", ["number two", "number twelve", "number twenty"], "number twelve"), M("How often does the bus come?", ["every ten minutes", "every hour", "every day"], "every ten minutes"),
         G("A ticket is one thousand five ___ tugrik.", ["hundred"]), TF("You buy the ticket from the driver.", "True"), M("When is the next bus?", ["at ten past three", "at half past three", "at three"], "at ten past three")]),
       ("a phone call", "утсаар ярих",
        "Emma: Hello, Alex. It's Emma. Are you free on Saturday? Alex: Yes, I am. Why? Emma: There is a new film at the cinema. It's a comedy. Alex: Great! What time is it on? Emma: At seven o'clock. "
        "Let's meet at six thirty outside the cinema. Alex: OK. Can Maya come too? Emma: Yes, of course. I'll ask her. Alex: And let's have pizza after the film. Emma: Good idea! See you on Saturday.",
        [M("What kind of film is it?", ["a comedy", "a horror film", "a cartoon"], "a comedy"), M("What time does the film start?", ["6:30", "7:00", "8:00"], "7:00"),
         G("They will meet outside the ___.", ["cinema"]), TF("Maya cannot come.", "False"), M("What will they eat after the film?", ["pizza", "rice", "ice cream"], "pizza")])],
"A2": [("changing a hotel booking", "захиалга өөрчлөх",
        "Receptionist: Hello, Grand Hotel. How can I help? Guest: Hi, I have a room booked for the twelfth of June, but I need to change it. Receptionist: What is your name, please? Guest: Chris James. "
        "Receptionist: Yes, I can see it. A single room for two nights. Guest: I'd like to arrive on the fourteenth instead, and stay for three nights. Receptionist: That's possible, but the price is higher on weekends. "
        "It will be ninety dollars a night instead of seventy. Guest: That's fine. Can I still have breakfast? Receptionist: Yes, it is included. Guest: Thank you.",
        [M("What does the guest want to change?", ["the room type", "the dates", "the hotel"], "the dates"), M("How many nights does he want now?", ["two", "three", "five"], "three"),
         G("The new price is ___ dollars a night.", ["ninety", "90"]), TF("Breakfast is not included.", "False"), M("Why is the price higher?", ["It is a weekend.", "It is a double room.", "There is a festival."], "It is a weekend.")]),
       ("a talk about recycling", "дахин боловсруулалтын тухай яриа",
        "Good morning, everyone. Today I'd like to talk about recycling in our school. Last year we recycled only fifteen per cent of our waste, but this year the figure is thirty-five per cent. "
        "This is mainly because each classroom now has three bins: one for paper, one for plastic and one for food. However, some students still put plastic bottles in the paper bin, which causes problems. "
        "Next month we will put pictures on the bins to make it clearer. Our target for next year is fifty per cent. Thank you for listening.",
        [M("What was last year's recycling figure?", ["fifteen per cent", "thirty-five per cent", "fifty per cent"], "fifteen per cent"), M("How many bins does each classroom have now?", ["two", "three", "four"], "three"),
         G("The target for next year is ___ per cent.", ["fifty", "50"]), TF("Pictures were put on the bins last month.", "False"), M("What problem does the speaker mention?", ["Bottles go into the paper bin.", "The bins are too small.", "There are not enough bins."], "Bottles go into the paper bin.")])],
}

WRITING = {
"A1": [("Write an email to a friend (about 40 words). Tell your friend about your weekend: where you went and what you did.", "Найздаа имэйл бичнэ үү (40 орчим үг). Амралтын өдрөө хаана очиж юу хийснээ бич.", 35),
       ("Write about your home (about 40 words). Say where it is, how many rooms it has and which room you like best.", "Гэрийнхээ тухай бичнэ үү (40 орчим үг). Хаана байдаг, хэдэн өрөөтэй, аль өрөө хамгийн таалагддагийг бич.", 35)],
"A2": [("Write an email (about 80 words) to a friend who is coming to visit you. Say what the weather will be like, what you plan to do together and what he or she should bring.", "Танд зочлох найздаа имэйл (80 орчим үг) бичнэ үү. Цаг агаар ямар байх, хамт юу хийхээр төлөвлөж буй, юу авчрах ёстойг бич.", 70),
       ("Write a short story (about 80 words) that begins: 'Last winter I lost something important.' Say what happened and how you felt.", "«Өнгөрсөн өвөл би чухал зүйлээ гээсэн.» гэж эхэлсэн богино түүх (80 орчим үг) бич. Юу болсон, ямар сэтгэгдэлтэй байснаа бич.", 70)],
}
