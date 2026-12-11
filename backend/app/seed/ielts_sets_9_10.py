"""IELTS practice sets 9 and 10 (original texts)."""
from app.seed.ielts_sets_lib import make_test, part, speaking_parts, writing_part

# ---------------- SET 9 ----------------
S9_LA = """Manager: Good evening, Westfield Sports Centre.
Caller: Hello. I'd like to hire a hall for a children's basketball tournament.
Manager: Certainly. Could I have your name?
Caller: Karina Volkova. V, O, L, K, O, V, A.
Manager: Thank you. Which day were you thinking of?
Caller: Sunday the second of April.
Manager: The main hall is free that day. It can hold two courts, and it costs sixty pounds an hour.
Caller: We'll need it from nine until one.
Manager: That's four hours, so two hundred and forty pounds. You can use the changing rooms at no extra charge.
Caller: Is there a kitchen?
Manager: There's a small café, but you can't bring your own food into the hall. We also have a first-aid room.
Caller: How many spectators can sit down?
Manager: There are seats for one hundred and twenty.
Caller: Perfect. Do you need a deposit?
Manager: Yes, fifty pounds, which we return if there is no damage. Could I take a contact number?
Caller: It's 07911 278 456."""
S9_LB = """Speaker: Good morning. Today I'd like to say something about food waste, a problem that is much bigger than most of us realise.
Around one third of all the food produced in the world is never eaten. In wealthy countries, a large part of this waste happens in homes. People buy more than they need, forget what is in the fridge, and throw away food that is still safe to eat because they misunderstand the dates on packaging.
It is worth explaining those dates. A "use by" date relates to safety, and food should not be eaten after it. A "best before" date, on the other hand, relates only to quality. Food may be perfectly good for days or even weeks afterwards.
Waste also has an environmental cost. When food rots in landfill, it produces methane, a gas that warms the planet more strongly than carbon dioxide. In addition, all the water and energy used to grow and transport the food is wasted.
There are simple steps to reduce waste. First, plan your meals and write a shopping list. Second, store food correctly, for example by keeping fruit and vegetables in separate drawers. Third, freeze leftovers. Finally, some supermarkets now sell "imperfect" vegetables at a lower price, which gives farmers a market for produce that would otherwise be thrown away."""
SET9 = {
    "listening": [
        part("Section 1: Hiring a sports hall", "1-р хэсэг: Спорт заал түрээслэх", [
            ("g", "Surname: ___", ["Volkova"], "V-O-L-K-O-V-A."), ("g", "Event: children's ___ tournament", ["basketball"], "Basketball tournament."),
            ("g", "Date: Sunday ___ April", ["2nd", "2", "second", "the second"], "The second of April."), ("g", "Hall holds ___ courts", ["2", "two"], "Two courts."),
            ("g", "Cost: £___ an hour", ["60", "sixty"], "Sixty pounds."), ("g", "Time: 9 a.m. to ___ p.m.", ["1", "one"], "Nine until one."),
            ("g", "Total cost: £___", ["240", "two hundred and forty"], "Two hundred and forty."), ("g", "There is a first-aid ___", ["room"], "A first-aid room."),
            ("g", "Seats for ___ spectators", ["120", "one hundred and twenty", "a hundred and twenty"], "One hundred and twenty."), ("g", "Deposit: £___", ["50", "fifty"], "Fifty pounds."),
        ], script=S9_LA, minutes=8),
        part("Section 2: Reducing food waste", "2-р хэсэг: Хоолны хаягдлыг бууруулах", [
            ("m", "What share of the world's food is never eaten?", ["one fifth", "one third", "one half"], "B", "One third."),
            ("m", "A 'use by' date relates to", ["quality", "safety", "price"], "B", "Safety."),
            ("m", "A 'best before' date relates to", ["quality", "safety", "storage"], "A", "Quality."),
            ("m", "Food rotting in landfill produces", ["oxygen", "methane", "water"], "B", "Methane."),
            ("m", "Some supermarkets sell 'imperfect' vegetables", ["at a lower price", "only online", "for free"], "A", "At a lower price."),
            ("g", "In rich countries a large part of waste happens in ___", ["homes", "households"], "In homes."),
            ("g", "People misunderstand the ___ on packaging", ["dates"], "The dates."),
            ("g", "Methane warms the planet more than carbon ___", ["dioxide"], "Carbon dioxide."),
            ("g", "Plan your meals and write a shopping ___", ["list"], "A shopping list."),
            ("g", "Freeze ___ to reduce waste", ["leftovers"], "Leftovers."),
        ], script=S9_LB, minutes=8),
    ],
    "reading": [
        part("Reading Passage 1: Languages at risk", "Унших эх 1: Устах аюулд орсон хэлүүд", [
            ("t", "Thousands of languages are spoken in the world today.", "true", "Paragraph A."),
            ("t", "Most people speak a language with few speakers.", "false", "Most speak a few large languages."),
            ("t", "A language is endangered when children no longer learn it.", "true", "Paragraph B."),
            ("t", "Recording old speakers is one way to preserve a language.", "true", "Paragraph D."),
            ("t", "Every endangered language has been recorded.", "not given", "Not stated."),
            ("m", "Paragraph B is mainly about", ["how languages become endangered", "the oldest languages", "translation software"], "A", "Children stop learning it."),
            ("m", "Paragraph C suggests that when a language disappears", ["knowledge and culture are lost too", "nothing changes", "people speak more clearly"], "A", "Culture is lost."),
            ("m", "The writer thinks technology", ["can help preserve languages", "is the cause of everything", "is irrelevant"], "A", "Apps and recordings help."),
            ("g", "Small communities may switch to a larger language to find ___.", ["work", "jobs"], "To find work."),
            ("g", "Some groups teach children in special ___ schools.", ["language", "immersion"], "Language schools."),
        ], passage="""Languages at risk

A. There are around seven thousand languages spoken in the world today, but they are very unevenly shared. A small number of languages, such as Mandarin, Spanish and English, are spoken by billions of people, while thousands of others have only a few hundred speakers.

B. Experts consider a language endangered when children stop learning it. Often this happens gradually: parents speak the local language at home, but the school, the media and the workplace use a different one, so young people see little use for the language of their grandparents. Small communities may also switch to a larger language in order to find work.

C. The loss is not only linguistic. Each language contains its own stories, songs and knowledge about the local environment, such as names for plants and weather patterns that no other language has. When the last speaker dies, much of this knowledge disappears with them.

D. Fortunately, there are ways to help. Linguists record elderly speakers and build dictionaries, and some communities have opened language schools in which young children are taught entirely in the traditional language. Technology also plays a part: mobile apps and online videos allow young people to learn at home and to share their language with others.

E. The writer concludes that although not every language can be saved, the efforts made so far show that decline is not inevitable, especially when communities themselves lead the work.""", limit="one", what="sentences", minutes=20),
        part("Reading Passage 2: The hidden cost of fast fashion", "Унших эх 2: Түргэн загварын далд өртөг", [
            ("y", "The writer believes that cheap clothes are always a bargain.", "no", "Hidden costs."),
            ("y", "The writer thinks consumers have a responsibility to buy less.", "yes", "Paragraph E."),
            ("y", "The writer says that all fashion companies ignore sustainability.", "no", "Some have started to change."),
            ("y", "The writer recommends that people should only buy second-hand clothes.", "not given", "No such claim."),
            ("m", "Paragraph B is mainly about", ["environmental damage", "advertising", "job creation"], "A", "Water and chemicals."),
            ("m", "How many times is an item of fast fashion often worn?", ["very few times", "hundreds of times", "exactly twenty"], "A", "Few times."),
            ("m", "What does the writer suggest about workers in factories?", ["they are often poorly paid", "they are well paid", "they are not mentioned"], "A", "Low pay."),
            ("g", "Producing cotton for a single shirt needs a great deal of ___.", ["water"], "Water."),
            ("g", "Clothes made from ___ release tiny plastic fibres when washed.", ["synthetic", "synthetics", "plastic"], "Synthetic fibres."),
            ("g", "Some companies now offer to ___ old garments.", ["recycle", "repair"], "Recycle."),
        ], passage="""The hidden cost of fast fashion

A. Walk into a high street store and you will find clothes at prices that seem too good to be true. New collections arrive every few weeks, and a shirt can cost less than a sandwich. This business model, known as fast fashion, has made it possible for shoppers to follow trends at very little expense.

B. However, the real price is paid elsewhere. Growing cotton for a single shirt takes a great deal of water, and the dyeing of fabrics releases chemicals into rivers near many factories. Many cheap garments are made from synthetic materials, which shed tiny plastic fibres into the water each time they are washed.

C. The human cost is also high. Workers in some factories are paid very little and work long hours in poor conditions. Because shops compete on price, companies push their suppliers to cut costs further, and the pressure passes down to the people who sew the clothes.

D. Furthermore, fast fashion creates mountains of waste. Items that are worn only a few times are thrown away, and most of them end up in landfill. Some companies have begun to respond, offering to recycle old garments or to repair them, though critics say these steps are still small compared with the scale of production.

E. The writer argues that change will require action from both industry and shoppers. Governments can set standards for the way clothes are made, but each of us also has a responsibility to buy less, choose better quality and keep our clothes for longer.""", limit="one", what="sentences", minutes=20),
    ],
    "writing": [
        writing_part(1, "The table shows the number of international tourist arrivals (in millions) in four regions in 2005, 2015 and 2025. Summarise the information by selecting and reporting the main features, and make comparisons where relevant.",
                     "Region        2005   2015   2025\nEurope         440    600    680\nAsia           160    280    420\nAmericas       130    190    250\nAfrica          30     55     90"),
        writing_part(2, "International tourism has grown rapidly over recent decades. Do the advantages of this development outweigh the disadvantages?"),
    ],
    "speaking": speaking_parts(
        ["Do you like to plan things in advance or do things on the spur of the moment?", "What is your favourite way to relax?", "Do you like taking photographs? Why or why not?", "How often do you visit your relatives?"],
        "Describe a festival or celebration in your country.\nYou should say: what it is, when it takes place, what people do, and explain why it is important to you.",
        ["Why do people enjoy celebrating together?", "Are traditional festivals becoming less important?", "How can tourism affect local traditions?"]),
}

# ---------------- SET 10 ----------------
S10_LA = """Receptionist: Good morning, Oakridge Medical Centre.
Caller: Good morning. I've just moved to the area and I'd like to register as a patient.
Receptionist: Of course. Can I have your full name?
Caller: Mei Lin Zhao. Zhao is Z, H, A, O.
Receptionist: And your date of birth?
Caller: The twenty-fourth of February, nineteen ninety-five.
Receptionist: Thank you. What's your new address?
Caller: Flat 8, Cedar House, Park Road.
Receptionist: And is there a telephone number we can use?
Caller: 07400 921 663.
Receptionist: We need you to come in and complete a form. Please bring proof of address, such as a bank statement, and some photographic identification.
Caller: Do I need an appointment for that?
Receptionist: No, registration is open on weekdays between ten and twelve.
Caller: How do I book an appointment with a doctor afterwards?
Receptionist: You can ring at eight in the morning, or use our online system. Appointments for the same day are limited, so booking early is advisable.
Caller: Thank you very much."""
S10_LB = """Lecturer: Today's topic is the design of public transport, and why some systems are used much more than others.
Research shows that people choose a bus or a train for three main reasons. The first is frequency. If a bus comes every ten minutes, passengers do not need to check a timetable; if it comes once an hour, they will often decide to drive instead.
The second reason is reliability. A service that is on time most of the time is far more valuable than one that is sometimes very fast and sometimes very late. Passengers dislike uncertainty more than they dislike a slightly longer journey.
The third reason is simplicity. Tickets that are easy to buy, maps that are easy to read, and clear signs inside stations all increase use. Some cities have introduced a single card that works on buses, trams and trains, and passenger numbers rose by about fifteen per cent.
Cost is also important, but it is not decisive. In one city, fares were reduced by a quarter, yet use increased only slightly, because the main problem was that the routes did not go where people needed to go.
Finally, safety and comfort matter, especially in the evening. Well-lit stops and real-time information screens help passengers feel secure while waiting."""
SET10 = {
    "listening": [
        part("Section 1: Registering at a medical centre", "1-р хэсэг: Эмнэлэгт бүртгүүлэх", [
            ("g", "Surname: ___", ["Zhao"], "Z-H-A-O."), ("g", "Date of birth: ___ February 1995", ["24th", "24", "twenty-fourth", "twenty fourth", "the twenty-fourth"], "The twenty-fourth of February."),
            ("g", "Address: Flat 8, ___ House", ["Cedar"], "Cedar House."), ("g", "Road: ___ Road", ["Park"], "Park Road."),
            ("g", "Telephone: 07400 921 ___", ["663"], "921 663."), ("g", "Proof of address, for example a bank ___", ["statement"], "A bank statement."),
            ("g", "Also bring photographic ___", ["identification", "id", "ID"], "Photographic identification."), ("g", "Registration is open between 10 a.m. and ___", ["12", "twelve", "noon"], "Between ten and twelve."),
            ("g", "Ring at ___ a.m. to book a doctor", ["8", "eight"], "At eight in the morning."), ("g", "Same-day appointments are ___", ["limited"], "Limited."),
        ], script=S10_LA, minutes=8),
        part("Section 2: Designing public transport", "2-р хэсэг: Нийтийн тээврийг зохион бүтээх", [
            ("m", "What is the first reason people choose public transport?", ["frequency", "comfort", "price"], "A", "Frequency."),
            ("m", "Passengers dislike ___ more than a longer journey", ["noise", "uncertainty", "crowds"], "B", "Uncertainty."),
            ("m", "A single card raised passenger numbers by about", ["five per cent", "fifteen per cent", "fifty per cent"], "B", "About fifteen per cent."),
            ("m", "When fares were reduced by a quarter, use", ["increased only slightly", "doubled", "fell"], "A", "Increased only slightly."),
            ("m", "In the evening, passengers feel safer with", ["well-lit stops", "cheaper tickets", "faster buses"], "A", "Well-lit stops and screens."),
            ("g", "A bus every ten minutes means passengers do not need a ___", ["timetable"], "A timetable."),
            ("g", "A service that is ___ most of the time is valuable", ["on time", "punctual"], "On time."),
            ("g", "Clear ___ inside stations increase use", ["signs"], "Clear signs."),
            ("g", "The main problem was that the ___ did not go where people needed", ["routes"], "The routes."),
            ("g", "Real-time information ___ help passengers while waiting", ["screens"], "Screens."),
        ], script=S10_LB, minutes=8),
    ],
    "reading": [
        part("Reading Passage 1: The bicycle through history", "Унших эх 1: Дугуйн түүх", [
            ("t", "The first bicycles had no pedals.", "true", "Paragraph A."),
            ("t", "The first bicycles were comfortable to ride.", "false", "They were uncomfortable."),
            ("t", "The safety bicycle had wheels of equal size.", "true", "Paragraph C."),
            ("t", "Women were not interested in cycling.", "false", "Cycling gave women freedom."),
            ("t", "Bicycles are now more popular than cars in every country.", "not given", "Not stated."),
            ("m", "Paragraph B is mainly about", ["early designs", "racing", "bicycle shops"], "A", "Early designs."),
            ("m", "What made cycling safer and more popular?", ["a chain and equal-sized wheels", "a larger front wheel", "heavier frames"], "A", "Chain and equal wheels."),
            ("m", "Paragraph E suggests that cities", ["are building cycle lanes", "ban bicycles", "ignore cyclists"], "A", "Cycle lanes."),
            ("g", "Riders of the first machines pushed themselves along with their ___.", ["feet"], "Feet."),
            ("g", "The ___ bicycle used a chain to drive the back wheel.", ["safety"], "Safety bicycle."),
        ], passage="""The bicycle through history

A. The first bicycle-like machine, built in the early nineteenth century, had no pedals at all. Riders sat on a wooden frame between two wheels and pushed themselves along the ground with their feet. It was fun to ride downhill, but hard work everywhere else.

B. Over the following decades, inventors experimented with different designs. Pedals were fixed to the front wheel, and in order to go faster, makers built that wheel larger and larger. These machines were fast but uncomfortable, and a fall from the high seat could be serious.

C. The breakthrough came with the safety bicycle, which had two wheels of equal size and a chain that drove the back wheel. It was easier to balance and much less dangerous, and it soon became popular with ordinary people. Pneumatic tyres, filled with air, made the ride smoother still.

D. The bicycle also changed society. For many working people it was the first affordable form of personal transport, allowing them to live further from their jobs. Women found that cycling gave them a new kind of freedom, and clubs and races became popular.

E. Today, as cities struggle with traffic and pollution, bicycles are returning to attention. Many cities are building cycle lanes and hiring schemes, and the writer concludes that this old invention may still have an important part to play in the future of urban life.""", limit="one", what="sentences", minutes=20),
        part("Reading Passage 2: Learning from mistakes", "Унших эх 2: Алдаанаасаа суралцах", [
            ("y", "The writer believes that mistakes are a normal part of learning.", "yes", "Paragraph A."),
            ("y", "The writer thinks that teachers should never correct mistakes.", "no", "Feedback is important."),
            ("y", "The writer says that fear of failure can stop people from trying.", "yes", "Paragraph C."),
            ("y", "The writer recommends that students should study alone.", "not given", "Not mentioned."),
            ("m", "Paragraph B is mainly about", ["how the brain responds to errors", "famous inventors", "school rules"], "A", "Brain activity."),
            ("m", "In the experiment, students who were praised for effort", ["tried harder tasks", "gave up sooner", "worked more slowly"], "A", "Chose harder tasks."),
            ("m", "The writer's main advice is to", ["treat mistakes as information", "avoid difficult tasks", "work faster"], "A", "Mistakes as information."),
            ("g", "When people make a mistake, ___ in certain parts of the brain increases.", ["activity"], "Activity increases."),
            ("g", "Praising ___ rather than ability encourages persistence.", ["effort"], "Effort."),
            ("g", "Many successful people describe their early ___ as useful.", ["failures", "mistakes"], "Failures."),
        ], passage="""Learning from mistakes

A. Nobody likes to be wrong. From an early age, many of us learn to associate mistakes with embarrassment, and we may avoid tasks in which we might fail. Yet researchers who study learning argue that errors are not a sign that something has gone wrong; they are a normal and necessary part of the process.

B. Experiments show that when people make a mistake, activity in certain parts of the brain increases. This extra attention seems to help them correct the error and to remember the right answer next time. Learners who receive clear feedback on their mistakes usually improve faster than those who are simply told the correct answer.

C. Attitude matters, too. In one study, two groups of students were given a puzzle. One group was praised for their intelligence, the other for their effort. When offered a choice of a harder or an easier puzzle next, most of the students praised for effort chose the harder one, whereas many of the others chose the easy one, apparently afraid of failing.

D. Many successful people describe their early failures as a valuable source of experience. They say that each setback taught them something that success could not.

E. The writer's advice is therefore to treat a mistake as information, not as a judgement. Teachers can help by creating a classroom in which students feel safe to try and fail, and learners can help themselves by asking what each error shows them.""", limit="one", what="sentences", minutes=20),
    ],
    "writing": [
        writing_part(1, "The table shows the average daily water use per person (in litres) for four purposes in two countries in 2020. Summarise the information by selecting and reporting the main features, and make comparisons where relevant.",
                     "Purpose          Country X   Country Y\nDrinking and cooking     20          15\nWashing and bathing      60          95\nToilet flushing          40          55\nGarden and cleaning      30          50"),
        writing_part(2, "Some people think that governments should ban advertising aimed at children, while others believe that this would limit freedom of choice. Discuss both views and give your own opinion."),
    ],
    "speaking": speaking_parts(
        ["What do you like most about your neighbourhood?", "Do you spend much time online? What for?", "How do you usually celebrate good news?", "Is there a sport you would like to try?"],
        "Describe a time when you learned something from a mistake.\nYou should say: what the mistake was, when it happened, what you learned, and explain how it changed what you do.",
        ["Why are some people afraid of failure?", "Should schools reward effort or results?", "How can companies encourage employees to learn from errors?"]),
}
TESTS = [make_test(n, sk, parts) for n, S in ((9, SET9), (10, SET10)) for sk, parts in S.items()]
