"""Extension for sets 1-5: sections 3 and 4 of Listening, a third Reading passage, and extra questions on passages 1 and 2."""
from app.seed.ielts_sets_lib import part

L = {}  # set -> [section 3, section 4]
R3 = {}  # set -> third passage
EXTRA = {}  # set -> {"reading": [items for passage 1, items for passage 2]}

# ================= SET 1 =================
L[1] = [
    part("Section 3: Planning a presentation", "3-р хэсэг: Илтгэл төлөвлөх", [
        ("m", "Why did the students choose the topic of urban transport?", ["it was suggested by the tutor", "it affects their daily lives", "there was a lot of information"], "B", "They both travel across the city every day."),
        ("m", "How will they divide the presentation?", ["each speaks about a different city", "one speaks and one answers questions", "each covers a different type of transport"], "C", "Buses, trams and bicycles."),
        ("m", "What does Ravi think about including statistics?", ["they should be on every slide", "they should be limited", "they are not necessary"], "B", "Too many numbers will bore the audience."),
        ("m", "The tutor has advised them to", ["practise in front of friends", "speak for no longer than twelve minutes", "read from notes"], "B", "A maximum of twelve minutes."),
        ("m", "What problem did Mina have with the survey?", ["too few people replied", "the questions were unclear", "it was too long"], "A", "Only thirty people replied."),
        ("m", "They agree that the final slide should", ["show a map", "summarise the main recommendation", "list all sources"], "B", "A clear recommendation."),
        ("m", "When will they next meet?", ["on Monday", "on Wednesday", "on Friday"], "B", "Wednesday afternoon."),
        ("g", "The presentation will be given on ___ morning.", ["Thursday"], "Thursday morning."),
        ("g", "They will use ___ to show the results of the survey.", ["charts", "graphs"], "Charts."),
        ("g", "Mina will print the ___ for the audience.", ["handouts", "handout"], "Handouts."),
    ], script="""Mina: Hi Ravi. Shall we sort out the presentation? I think it's a good idea to talk about urban transport.
Ravi: Yes, I'm happy with the topic. We both travel across the city every day, so we know the problems.
Mina: Right. How shall we divide it? One idea is that you talk about buses and trams, and I talk about bicycles.
Ravi: That's fine, we'll each cover a different type of transport, and then give our recommendation together.
Mina: Good. Now, about the survey I did, I'm afraid only thirty people replied, so the results aren't very strong.
Ravi: That's okay, we can say it was a small sample. I think we should use charts to show the results, but not too many numbers. If every slide is full of statistics, the audience will lose interest.
Mina: I agree, we should limit them. The tutor said we mustn't speak for longer than twelve minutes, and we present on Thursday morning.
Ravi: So we need to practise. What about the last slide?
Mina: I think it should summarise our main recommendation, so that people remember it.
Ravi: Perfect. Shall we meet on Wednesday afternoon to rehearse?
Mina: Yes. I'll print the handouts before then.""", minutes=7),
    part("Section 4: Green spaces in cities", "4-р хэсэг: Хотын ногоон талбай", [
        ("g", "Parks help to reduce the ___ of the air in summer.", ["temperature"], "Cool the air."),
        ("g", "Trees absorb ___ and noise.", ["pollution"], "Pollution and noise."),
        ("g", "People who live near parks take more ___.", ["exercise"], "More exercise."),
        ("g", "Small gardens on roofs are called ___ roofs.", ["green"], "Green roofs."),
        ("g", "Parks work as meeting places for different ___ groups.", ["age"], "Age groups."),
        ("g", "A city in the study planted ___ thousand trees.", ["20", "twenty"], "Twenty thousand."),
        ("g", "Property near parks usually has a higher ___.", ["value", "price"], "A higher value."),
        ("g", "Parks need regular ___ to stay safe.", ["maintenance"], "Maintenance."),
        ("g", "Many cities involve ___ in planting projects.", ["volunteers"], "Volunteers."),
        ("g", "The main challenge is the shortage of ___.", ["land", "space"], "Land."),
    ], script="""Lecturer: Today I'd like to look at green spaces in cities and why planners consider them so important.
Firstly, the environmental benefits. Parks help to reduce the temperature of the air in summer, because trees give shade and release water vapour. Trees also absorb pollution and noise.
Secondly, health. People who live near parks usually take more exercise, and studies suggest that they also report lower stress.
In addition, parks work as meeting places for different age groups, from children to retired people, which strengthens the community.
Cities are looking for creative solutions. Small gardens on roofs, called green roofs, add plants even where there is no free land. One city in a recent study planted twenty thousand trees along its streets in five years.
There are economic benefits, too. Property near parks usually has a higher value, and visitors spend money in nearby shops.
However, green spaces are not free. They need regular maintenance to stay clean and safe. Many cities involve volunteers in planting projects, which reduces costs and gives residents a sense of ownership.
The main challenge today remains the shortage of land, especially in the centre of large cities.""", minutes=7),
]
R3[1] = part("Reading Passage 3: The science of taste", "Унших эх 3: Амтын шинжлэх ухаан", [
    ("m", "Paragraph B is mainly about", ["the five basic tastes", "the history of cooking", "taste and smell together"], "A", "Sweet, sour, salty, bitter, savoury."),
    ("m", "Paragraph C is mainly about", ["the role of smell", "dangers of sugar", "cooking methods"], "A", "Smell supplies most flavour."),
    ("m", "Paragraph D is mainly about", ["differences between people", "the cost of food", "restaurant design"], "A", "Genes and taste sensitivity."),
    ("m", "The writer's final point is that", ["children can learn to like new foods", "taste cannot change", "food should be bland"], "A", "Repeated exposure changes taste."),
    ("t", "The tongue has separate regions for each taste.", "false", "This idea is a myth."),
    ("t", "Holding your nose can make food taste weaker.", "true", "Smell supplies much of flavour."),
    ("t", "Bitter tastes may once have warned humans about poison.", "true", "Paragraph B."),
    ("t", "Everyone experiences bitter foods in the same way.", "false", "People differ."),
    ("t", "Children dislike vegetables because of their parents.", "not given", "Not stated."),
    ("g", "The tongue is covered in tiny taste ___.", ["buds"], "Taste buds."),
    ("g", "Much of what we call taste is really ___.", ["smell"], "Smell."),
    ("g", "Some people are very sensitive to ___ foods.", ["bitter"], "Bitter."),
    ("g", "Children may need to try a new food ten ___ before liking it.", ["times"], "Ten times."),
    ("g", "Cooking can change the ___ of food.", ["flavour", "flavor"], "Flavour."),
], passage="""The science of taste

A. We use the word taste every day, but what happens when we eat is more complicated than most people imagine. The tongue is covered in thousands of tiny taste buds, and each of them contains cells that respond to chemicals in food. The old idea that different regions of the tongue are responsible for different tastes has been shown to be a myth.

B. Scientists identify five basic tastes: sweet, sour, salty, bitter and savoury. Each probably had a purpose. Sweetness signalled energy-rich foods, saltiness helped the body keep its mineral balance, and a bitter taste may once have warned humans that a plant was poisonous.

C. Yet taste buds supply only part of the story. Most of what we call taste is really smell. When we chew, molecules travel from the back of the mouth to the nose, and the brain combines both signals into flavour. This is why food seems almost tasteless when we have a cold, or when we hold our noses.

D. People do not all taste alike. Some are extremely sensitive to bitter foods such as cabbage or coffee and find them unpleasant, whereas others hardly notice the bitterness. Differences in genes explain part of this variation, although age and experience also play a role.

E. Fortunately, taste is not fixed. Many children reject a new vegetable the first time they see it, but studies show that they may need to try it ten times or more before they accept it. Cooking methods can change the flavour of food as well, and it is often a way of making vegetables more attractive.

F. The writer concludes that understanding the science of taste can help parents, chefs and food producers encourage healthier eating, because the brain can learn to enjoy what it first rejected.""", limit="one", what="sentences", minutes=20)
EXTRA[1] = {"reading": [
    [("g", "Beavers were hunted for their fur and for a ___ used in medicine.", ["substance"], "A substance used in medicine."),
     ("g", "After beavers arrived, the peak flow of water fell by about ___ per cent.", ["thirty", "30"], "About thirty per cent."),
     ("t", "Frogs, dragonflies, birds and fish all use the shallow ponds beavers create.", "true", "Paragraph C.")],
    [("g", "A large comparison found no clear link between computer use and students' ___ in reading or mathematics.", ["scores"], "Scores."),
     ("g", "Teachers spend part of each class making sure pupils are looking at the right ___.", ["screen"], "The right screen."),
     ("y", "The writer thinks pupils who use computers heavily may do worse than moderate users.", "yes", "Heavy users did worse.")]]}

# ================= SET 2 =================
L[2] = [
    part("Section 3: Choosing a research topic", "3-р хэсэг: Судалгааны сэдэв сонгох", [
        ("m", "Why did Amira reject her first topic?", ["it was too broad", "it was too expensive", "someone else had done it"], "A", "Too broad for a short project."),
        ("m", "Her tutor suggests that she should", ["interview local shopkeepers", "use only published data", "work in a group"], "A", "Interview shopkeepers."),
        ("m", "What does Amira worry about?", ["the time available", "her English", "the cost of travel"], "A", "Limited time."),
        ("m", "The tutor recommends starting with", ["a literature review", "a questionnaire", "a pilot study"], "C", "A small pilot study."),
        ("m", "The deadline for the proposal is", ["next Monday", "next Friday", "the end of the month"], "B", "Next Friday."),
        ("m", "Amira should keep a record of", ["her sources", "her expenses", "her emails"], "A", "Sources."),
        ("m", "The tutor will", ["read a draft of the proposal", "write the questions", "contact the shops"], "A", "Read the draft."),
        ("g", "The topic is about the effect of ___ on small shops.", ["supermarkets"], "Supermarkets."),
        ("g", "The pilot study should involve ___ shops.", ["5", "five"], "Five."),
        ("g", "Amira will email her draft by ___.", ["Wednesday"], "Wednesday."),
    ], script="""Tutor: Come in, Amira. How is your research project going?
Amira: Not so well. I changed my topic because my first idea was too broad for a short project. Now I want to look at the effect of supermarkets on small shops.
Tutor: That's more focused. How will you collect your information?
Amira: I thought of using published data only.
Tutor: I'd suggest that you interview local shopkeepers as well. It will give you information that statistics can't.
Amira: That's a good idea, but I'm worried about the time. I only have six weeks.
Tutor: Then start with a small pilot study. Visit about five shops and see which questions work.
Amira: All right. When do I need to hand in the proposal?
Tutor: By next Friday. Please keep a record of all your sources from now on, so you don't have to look for them at the end.
Amira: I will. Could you read my draft before I submit it?
Tutor: Of course. Email it to me by Wednesday and I'll give you comments.""", minutes=7),
    part("Section 4: The history of public parks", "4-р хэсэг: Нийтийн цэцэрлэгт хүрээлэнгийн түүх", [
        ("g", "Early parks were created for ___ families only.", ["wealthy", "rich"], "Wealthy families."),
        ("g", "The first public parks opened in the ___ century.", ["nineteenth", "19th"], "Nineteenth century."),
        ("g", "Cities were crowded and ___ at that time.", ["dirty", "polluted"], "Dirty."),
        ("g", "Designers added ___ for children.", ["playgrounds", "playground"], "Playgrounds."),
        ("g", "Many parks had a ___ where bands could play.", ["bandstand"], "Bandstand."),
        ("g", "Rules often forbade walking on the ___.", ["grass"], "Grass."),
        ("g", "During wars, parks were sometimes used to grow ___.", ["food", "vegetables"], "Food."),
        ("g", "In the twentieth century, parks became places for ___ events.", ["sporting", "sports", "sport"], "Sporting events."),
        ("g", "Today parks host ___ and music festivals.", ["markets", "market"], "Markets."),
        ("g", "Parks need to adapt to ___ weather.", ["extreme", "hotter"], "Extreme weather."),
    ], script="""Speaker: This talk is about the history of public parks. Early parks were created for wealthy families, who owned large estates, and ordinary people were not allowed to enter.
The first public parks opened in the nineteenth century. At that time, cities were crowded and dirty, and reformers believed that fresh air and open space would improve people's health and behaviour.
Designers soon discovered that parks needed more than trees. They added playgrounds for children, paths for walking, and many parks had a bandstand where musicians could play on summer evenings.
The rules were strict. Notices often forbade walking on the grass, and some parks closed at sunset.
During times of war, parks were sometimes used to grow food, and flower beds were turned into vegetable gardens.
In the twentieth century, parks became places for sporting events, with football pitches and tennis courts.
Today they host markets and music festivals, and they are also important for wildlife.
In the future, parks will have to adapt to extreme weather, such as heat waves and heavy rain, and planners are already choosing plants that need less water.""", minutes=7),
]
R3[2] = part("Reading Passage 3: How bees communicate", "Унших эх 3: Зөгийнүүд хэрхэн харилцдаг вэ", [
    ("m", "Paragraph B is mainly about", ["the waggle dance", "the life of the queen", "honey production"], "A", "Dance communicates direction and distance."),
    ("m", "Paragraph C is mainly about", ["how scientists tested the dance", "how bees build hives", "bee diseases"], "A", "Experiments with feeders."),
    ("m", "Paragraph D is mainly about", ["smell as a signal", "winter survival", "bee colours"], "A", "Scent signals."),
    ("m", "What does the writer suggest in the final paragraph?", ["bee communication is surprisingly complex", "bees are not intelligent", "the dance is rare"], "A", "Complex."),
    ("y", "The writer believes the waggle dance was easy to understand.", "no", "It took years to decode."),
    ("y", "The writer thinks the angle of the dance shows the direction of the food.", "yes", "Angle relative to the sun."),
    ("y", "The writer says all bee species perform the dance.", "no", "Only some species."),
    ("y", "The writer says bees prefer red flowers.", "not given", "Not mentioned."),
    ("y", "The writer feels bees deserve more protection.", "not given", "No recommendation."),
    ("g", "A bee that finds food returns to the hive and performs a ___.", ["dance"], "Dance."),
    ("g", "The longer the dance, the greater the ___ to the food.", ["distance"], "Distance."),
    ("g", "Bees use the position of the ___ as a reference.", ["sun"], "The sun."),
    ("g", "Bees also use ___ to tell others about the hive's health.", ["scent", "smell"], "Scent."),
    ("g", "A hive may contain tens of ___ of bees.", ["thousands"], "Thousands."),
], passage="""How bees communicate

A. A hive may contain tens of thousands of bees, yet the colony works as a single organism. Workers collect food, guard the entrance and care for the young, and they need to coordinate their work without any leader giving orders. The way they do this has fascinated scientists for a century.

B. The best-known method is the waggle dance. When a bee finds a good source of nectar, it returns to the hive and dances on the vertical surface of the comb. The angle of the dance in relation to the vertical shows the direction of the food in relation to the sun, and the longer the dance lasts, the greater the distance to the flowers.

C. It took years for researchers to decode this message. In one famous series of experiments, scientists placed feeders at different distances and directions and watched where the recruits arrived. The bees went to the right place almost every time, proving that the dance contained real information.

D. Dancing is not the only signal. Bees also use scent. Each hive has its own smell, which lets guards identify intruders, and a queen releases chemicals that tell workers that she is healthy and that the colony should stay together. When she is weak, the smell changes and the workers begin to prepare a new queen.

E. Not every species behaves in the same way. Some kinds of bees perform a simple form of the dance, and others do not dance at all, which has led researchers to ask how the behaviour evolved.

F. Taken together, the findings show that bee communication is surprisingly complex, and that tiny insects can share information in ways that were once thought to belong only to humans.""", limit="one", what="sentences", minutes=20)
EXTRA[2] = {"reading": [
    [("g", "Experts suggest that people of that age need between eight and ___ hours of sleep.", ["ten"], "Between eight and ten."),
     ("t", "Test results in the schools that changed start times rose slightly.", "true", "Paragraph C."),
     ("g", "Students in the trial slept on average an ___ more each night.", ["hour"], "An hour more.")],
    [("g", "Vegetables picked in the morning can be sold in a nearby shop by ___.", ["lunchtime"], "By lunchtime."),
     ("g", "Plants on a roof absorb ___, reducing the amount that rushes into drains.", ["rainwater"], "Rainwater."),
     ("t", "Rooftop farms usually make a profit in their first few years.", "false", "They rarely do.")]]}

# ================= SET 3 =================
L[3] = [
    part("Section 3: A laboratory experiment", "3-р хэсэг: Лабораторийн туршилт", [
        ("m", "What was the aim of the experiment?", ["to test how temperature affects plant growth", "to compare two fertilisers", "to measure rainfall"], "A", "Temperature and growth."),
        ("m", "Why were the results unusual?", ["the plants grew faster in the cold", "the plants did not grow at all", "the measurements were lost"], "A", "Faster in the cold room."),
        ("m", "What mistake did Jo make?", ["she forgot to water the plants", "she used different soil", "she measured too late"], "B", "Different soil."),
        ("m", "What does the supervisor advise?", ["repeat the experiment", "change the topic", "use more plants"], "A", "Repeat."),
        ("m", "How long will the new experiment take?", ["two weeks", "four weeks", "six weeks"], "B", "Four weeks."),
        ("m", "In the report, Jo should", ["explain the unusual results", "hide the mistake", "shorten the method"], "A", "Explain."),
        ("m", "The report is due", ["in March", "in April", "in May"], "B", "April."),
        ("g", "The plants were grown in two ___.", ["rooms"], "Two rooms."),
        ("g", "Jo measured the height of each plant every ___.", ["day", "morning"], "Every day."),
        ("g", "The results will be shown in a ___.", ["graph", "chart"], "A graph."),
    ], script="""Supervisor: Hello, Jo. How did your experiment go?
Jo: It was interesting, but the results were strange. I was testing how temperature affects plant growth, so I grew some seeds in two rooms, one warm and one cold.
Supervisor: And what did you find?
Jo: The plants grew faster in the cold room, which is the opposite of what I expected. I measured the height of each plant every day.
Supervisor: That is unusual. Did you treat both groups in the same way?
Jo: Well, I realised later that I used different soil in the two rooms, by mistake.
Supervisor: That could explain it. I'd advise you to repeat the experiment with the same soil.
Jo: How long should I allow?
Supervisor: About four weeks. Meanwhile, start writing the report, and be honest about what happened. You should explain the unusual results rather than hide them.
Jo: Should I show the data in a table?
Supervisor: A graph would be clearer. The report is due in April.""", minutes=7),
    part("Section 4: The development of cinema", "4-р хэсэг: Кино урлагийн хөгжил", [
        ("g", "Early films were short and had no ___.", ["sound"], "No sound."),
        ("g", "Audiences watched in small ___ theatres.", ["local", "street"], "Small local theatres."),
        ("g", "A pianist played ___ during the films.", ["music"], "Music."),
        ("g", "Sound films appeared in the ___.", ["1920s", "twenties"], "In the 1920s."),
        ("g", "Colour became common after the ___ war.", ["second", "2nd"], "After the second war."),
        ("g", "Television reduced ___ numbers in the 1950s.", ["audience", "cinema"], "Audience numbers."),
        ("g", "Studios responded with larger ___.", ["screens", "screen"], "Larger screens."),
        ("g", "Special ___ made fantasy films possible.", ["effects"], "Special effects."),
        ("g", "Today many people watch films on ___.", ["phones", "streaming"], "Phones."),
        ("g", "Cinemas now offer ___ seats.", ["comfortable", "luxury"], "Comfortable seats."),
    ], script="""Lecturer: In this lecture I want to trace the development of cinema. The earliest films were short and had no sound. Audiences watched them in small local theatres, and a pianist played music during the screening to create atmosphere.
Sound films appeared in the 1920s, and they quickly replaced silent films, because audiences preferred to hear the actors speak.
Colour was experimented with early on, but it became common only after the second world war, when the technology became cheaper.
In the 1950s, the arrival of television reduced audience numbers in cinemas. Studios responded with larger screens and wider pictures, offering something that a small television could not.
Later, special effects made it possible to create fantasy worlds, and films became more spectacular.
Today, many people watch films on phones or by streaming, so cinemas have to offer more. Many now provide comfortable seats and good food in order to attract audiences.
The industry has changed enormously, but the basic idea, telling stories with moving images, has stayed the same.""", minutes=7),
]
R3[3] = part("Reading Passage 3: The psychology of colour", "Унших эх 3: Өнгөний сэтгэл судлал", [
    ("m", "Paragraph B is mainly about", ["colour and emotion", "colour in nature", "colour blindness"], "A", "Colours associated with feelings."),
    ("m", "Paragraph C is mainly about", ["colour in shops and restaurants", "colour in schools", "colour in sport"], "A", "Retail and food."),
    ("m", "Paragraph D is mainly about", ["differences between cultures", "paint prices", "light bulbs"], "A", "Cultures differ."),
    ("m", "What is the writer's main conclusion?", ["colour influences us, but not in a simple way", "colour has no effect", "red is the best colour"], "A", "Not simple."),
    ("t", "People link blue with calm in many studies.", "true", "Paragraph B."),
    ("t", "Red is always connected with danger in every culture.", "false", "Differs by culture."),
    ("t", "Restaurants sometimes use warm colours to encourage appetite.", "true", "Paragraph C."),
    ("t", "Painting a room blue will certainly improve sleep.", "false", "Not certain."),
    ("t", "Children prefer bright colours to dark ones.", "not given", "Not stated."),
    ("g", "White is linked with ___ in some countries.", ["mourning"], "Mourning."),
    ("g", "Shops may use red for ___ signs.", ["sale"], "Sale signs."),
    ("g", "Designers believe that colour affects the way people feel and ___.", ["behave", "behave."], "Behave."),
    ("g", "Experiments show that results can ___ between people.", ["vary", "differ"], "Vary."),
    ("g", "Colour should be chosen ___ for each purpose.", ["carefully"], "Carefully."),
], passage="""The psychology of colour

A. Designers, advertisers and architects all believe that colour affects the way people feel and behave. Psychologists have studied the subject for decades, but the results are less clear than popular books suggest.

B. Many studies link certain colours with particular emotions. Blue is often associated with calm and trust, while red is connected with energy and danger. Yellow is thought to be cheerful, and green is linked with nature and relaxation. Such associations may be partly learned from everyday life, where we see blue skies and red warning signs.

C. Businesses make use of these links. Many shops use red for sale signs because it attracts attention, and some restaurants choose warm colours such as orange and yellow in the belief that they encourage appetite. Banks and hospitals often prefer blue and green in order to suggest safety and calm.

D. However, meanings differ between cultures. In some countries white is the colour of weddings, while in others it is connected with mourning. Red may mean good luck in one place and danger in another. It is therefore risky to assume that a colour has the same effect on everyone.

E. Experiments also show that results can vary between individuals, depending on age, experience and even the room in which the colours are seen. A bedroom painted blue will not necessarily help people sleep better, although many people say they enjoy it.

F. The writer concludes that colour does influence us, but not in a simple or predictable way. It should be chosen carefully for each purpose rather than according to rigid rules.""", limit="one", what="sentences", minutes=20)
EXTRA[3] = {"reading": [
    [("g", "Bleached corals can regain their algae within ___ when the water cools.", ["weeks"], "Within weeks."),
     ("t", "Reefs close to polluted rivers recover fastest.", "false", "Those far from polluted rivers recover fastest."),
     ("g", "Corals are tiny ___ that live in partnership with algae.", ["animals"], "Tiny animals.")],
    [("g", "A single low ___ was introduced for letters sent anywhere in the country.", ["price"], "A single low price."),
     ("t", "The reform was soon copied in other countries.", "true", "Paragraph B."),
     ("g", "Mail was sorted on moving ___.", ["trains"], "On moving trains.")]]}

# ================= SET 4 =================
L[4] = [
    part("Section 3: A group project on renewable energy", "3-р хэсэг: Сэргээгдэх эрчим хүчний бүлгийн төсөл", [
        ("m", "What will the group's project be about?", ["wind power in the region", "solar power in schools", "energy prices"], "B", "Solar in schools."),
        ("m", "Why did they reject wind power?", ["it is too noisy", "there is not enough wind nearby", "it is too complicated"], "B", "Not enough wind."),
        ("m", "Who will contact the schools?", ["Lena", "Marcus", "the tutor"], "A", "Lena."),
        ("m", "What does Marcus offer to do?", ["design the questionnaire", "write the introduction", "make the poster"], "A", "Questionnaire."),
        ("m", "The final report should be", ["3,000 words", "4,000 words", "5,000 words"], "A", "3,000 words."),
        ("m", "How will they share the files?", ["by email", "on a shared drive", "on paper"], "B", "Shared drive."),
        ("m", "They agree to meet", ["twice a week", "once a week", "once a month"], "B", "Once a week."),
        ("g", "The project must be finished by the end of ___.", ["November"], "November."),
        ("g", "The first stage is to find ___ schools.", ["six", "6"], "Six."),
        ("g", "The group will present in the ___ building.", ["science"], "Science building."),
    ], script="""Lena: Right, we've agreed on solar power in schools, haven't we?
Marcus: Yes. We rejected wind power because there isn't enough wind near here.
Tom: Fine. What's the first step?
Lena: We need to find six schools that have solar panels. I'll contact them.
Marcus: And I could design the questionnaire for the teachers, if you like.
Tom: Good. I'll write the introduction and the summary.
Lena: Remember, the final report must be three thousand words, and the deadline is the end of November.
Marcus: Should we share the files by email?
Tom: A shared drive would be better, then everyone can see the latest version.
Lena: Agreed. And can we meet once a week to check progress?
Tom: Yes. We'll also present in the science building, so we should book a room soon.""", minutes=7),
    part("Section 4: Plastic in the oceans", "4-р хэсэг: Далай дахь хуванцар", [
        ("g", "Millions of tonnes of plastic enter the ___ every year.", ["oceans", "ocean", "sea"], "Oceans."),
        ("g", "Large pieces break into tiny ___.", ["fragments", "pieces"], "Fragments."),
        ("g", "Sea birds often mistake plastic for ___.", ["food"], "Food."),
        ("g", "Turtles may swallow plastic ___.", ["bags", "bag"], "Bags."),
        ("g", "Plastic can travel thousands of ___ on currents.", ["kilometres", "kilometers", "miles"], "Kilometres."),
        ("g", "Fishing ___ are a major source.", ["nets", "net"], "Fishing nets."),
        ("g", "Volunteers clean ___ in many countries.", ["beaches", "beach"], "Beaches."),
        ("g", "Some countries have banned plastic ___.", ["bags", "bag"], "Plastic bags."),
        ("g", "New materials are made from ___.", ["seaweed", "plants"], "Seaweed."),
        ("g", "The most effective solution is to produce ___ plastic.", ["less", "fewer"], "Less plastic."),
    ], script="""Speaker: Millions of tonnes of plastic enter the oceans every year, and the problem is growing. Large pieces break into tiny fragments, which are almost impossible to remove from the water.
The damage to wildlife is serious. Sea birds often mistake plastic for food, and turtles may swallow plastic bags, which look like jellyfish.
Plastic does not stay in one place. It can travel thousands of kilometres on ocean currents, so waste dropped in one country may end up on another continent.
The sources are varied. Some come from rivers and cities, but fishing nets are also a major source, because they are often lost or abandoned at sea.
There are many efforts to help. Volunteers clean beaches in many countries, and some governments have banned plastic bags in shops. Scientists are also developing new materials made from seaweed, which can dissolve harmlessly.
However, cleaning is not enough. The most effective solution, experts agree, is to produce less plastic in the first place.""", minutes=7),
]
R3[4] = part("Reading Passage 3: Irrigation in the ancient world", "Унших эх 3: Эртний ертөнцийн усалгаа", [
    ("m", "Paragraph B is mainly about", ["early canals", "modern pumps", "river names"], "A", "Early canals."),
    ("m", "Paragraph C is mainly about", ["organising the work", "religion", "trade"], "A", "Organising workers."),
    ("m", "Paragraph D is mainly about", ["problems caused by irrigation", "new tools", "wars"], "A", "Salt in soil."),
    ("m", "The writer's conclusion is that", ["ancient farmers had useful lessons for today", "irrigation is obsolete", "rivers are unimportant"], "A", "Lessons."),
    ("y", "The writer believes farming was possible without water control in dry regions.", "no", "Irrigation was essential."),
    ("y", "The writer thinks the canals required large teams of workers.", "yes", "Paragraph C."),
    ("y", "The writer says salt damaged some farmland.", "yes", "Paragraph D."),
    ("y", "The writer claims ancient engineers were more skilled than modern ones.", "not given", "Not stated."),
    ("y", "The writer says some systems are still used today.", "yes", "Paragraph E."),
    ("g", "In dry regions, rivers provided the water for ___.", ["farming", "crops"], "Farming."),
    ("g", "Farmers dug ___ to bring water to fields.", ["canals", "channels"], "Canals."),
    ("g", "Officials decided when each farmer could take ___.", ["water"], "Water."),
    ("g", "Too much water left ___ in the soil.", ["salt"], "Salt."),
    ("g", "Some ancient channels are still in ___.", ["use"], "In use."),
], passage="""Irrigation in the ancient world

A. In regions where rainfall is low, farming has always depended on rivers. The earliest civilisations grew up beside great rivers, and their success rested on the ability to bring water to dry fields at the right moment. Without irrigation, harvests would have been small and uncertain.

B. The first systems were simple. Farmers dug canals from the river to nearby fields, and they used gates of wood or stone to control the flow. Over time, the canals grew longer and more complicated, and some carried water for many kilometres across the plain.

C. Building and maintaining such systems required organisation. Thousands of workers had to dig, repair and clean the channels each year, so rulers appointed officials who decided when each farmer could take water. In this way irrigation helped to create the first governments and written laws.

D. Irrigation brought problems, too. When fields were watered too much and too often, the water evaporated and left salt in the soil. Over centuries the salt made some land so poor that crops would no longer grow, and farmers had to abandon it.

E. Yet the achievements were remarkable, and some ancient channels are still in use today. Engineers who study them have found that their gentle slopes and clever gates were well suited to the local conditions.

F. The writer concludes that ancient farmers, by learning from both success and failure, have useful lessons for those who must manage water today.""", limit="one", what="sentences", minutes=20)
EXTRA[4] = {"reading": [
    [("g", "The Arctic tern flies many thousands of ___.", ["kilometres"], "Kilometres."),
     ("t", "In a planetarium, birds turned to face the direction the artificial stars indicated.", "true", "Paragraph B."),
     ("g", "Several cities switch off decorative ___ during the peak migration weeks.", ["lighting"], "Lighting.")],
    [("g", "More than ___ of adults believe they have too little free time.", ["half"], "More than half."),
     ("t", "Employees who stopped checking email after work reported sleeping better.", "true", "Paragraph B."),
     ("g", "Some experts suggest writing free time in the ___.", ["diary"], "In the diary.")]]}

# ================= SET 5 =================
L[5] = [
    part("Section 3: Discussing an internship", "3-р хэсэг: Дадлагын талаар ярилцах", [
        ("m", "Where did Nadia do her internship?", ["in a hospital", "in a design company", "in a bank"], "B", "Design company."),
        ("m", "What did she find most useful?", ["working in a team", "using new software", "meeting clients"], "A", "Team work."),
        ("m", "What was difficult at first?", ["the long hours", "the travel", "understanding the instructions"], "C", "Instructions."),
        ("m", "Her supervisor praised her", ["creativity", "punctuality", "typing speed"], "A", "Creativity."),
        ("m", "What does the tutor suggest she mention in her report?", ["problems she solved", "her salary", "her holidays"], "A", "Problems solved."),
        ("m", "How long should the report be?", ["1,500 words", "2,500 words", "3,500 words"], "B", "2,500 words."),
        ("m", "The report must be submitted", ["online", "in person", "by post"], "A", "Online."),
        ("g", "The internship lasted ___ weeks.", ["8", "eight"], "Eight weeks."),
        ("g", "Nadia worked on a ___ for a local café.", ["logo"], "Logo."),
        ("g", "The report should include a ___ of the experience.", ["reflection", "summary"], "Reflection."),
    ], script="""Tutor: Nadia, I'd like to hear about your internship.
Nadia: I worked for eight weeks in a design company. It was a great experience.
Tutor: What did you find most useful?
Nadia: Working in a team. At university we usually work alone, but there I had to share ideas every day.
Tutor: Was anything difficult?
Nadia: At first I found it hard to understand the instructions, because the clients wanted things quickly. My supervisor praised my creativity, though, and I worked on a logo for a local café.
Tutor: Excellent. In your report, mention the problems you solved, and include a reflection on what you learned.
Nadia: How long should it be?
Tutor: About two and a half thousand words. And submit it online by the end of the month.""", minutes=7),
    part("Section 4: Wildlife in cities", "4-р хэсэг: Хотын зэрлэг амьтад", [
        ("g", "Foxes have adapted to life in ___.", ["cities", "city", "towns"], "Cities."),
        ("g", "They eat ___ left in bins.", ["food", "waste"], "Food."),
        ("g", "Birds nest on ___ of tall buildings.", ["ledges", "roofs"], "Ledges."),
        ("g", "Gardens act as small ___ for insects.", ["habitats", "reserves"], "Habitats."),
        ("g", "Bats may roost in old ___.", ["buildings", "bridges"], "Buildings."),
        ("g", "Traffic is a danger to ___ animals.", ["small", "wild"], "Small animals."),
        ("g", "Some cities build ___ so that animals can cross roads.", ["bridges", "tunnels"], "Bridges."),
        ("g", "Residents can help by planting ___ flowers.", ["native", "wild"], "Native."),
        ("g", "Feeding wild animals may cause ___ problems.", ["health"], "Health."),
        ("g", "Wildlife can improve people's ___.", ["wellbeing", "well-being", "mood"], "Wellbeing."),
    ], script="""Lecturer: Many people think of cities as places without wildlife, but a surprising number of animals have adapted to life there. Foxes, for example, are now common in many cities, where they eat food left in bins.
Birds find new places to nest on ledges of tall buildings, which are similar to cliffs. Gardens act as small habitats for insects, and bats may roost in old buildings.
Of course there are dangers. Traffic is a particular danger to small animals, so some cities build bridges or tunnels so that they can cross roads safely.
What can residents do? Planting native flowers provides food for insects, and leaving a corner of the garden wild gives shelter. On the other hand, feeding wild animals may cause health problems, because the food is not suitable for them.
There are benefits for people, too. Contact with wildlife can improve people's wellbeing, and children who see animals in the city often become more interested in nature.""", minutes=7),
]
R3[5] = part("Reading Passage 3: The origins of money", "Унших эх 3: Мөнгөний гарал үүсэл", [
    ("m", "Paragraph B is mainly about", ["problems with barter", "banks", "paper"], "A", "Barter problems."),
    ("m", "Paragraph C is mainly about", ["objects used as money", "taxes", "credit cards"], "A", "Shells, metals."),
    ("m", "Paragraph D is mainly about", ["coins", "gold mines", "markets"], "A", "Coins."),
    ("m", "The writer concludes that", ["money is based on trust", "coins are better than notes", "barter is best"], "A", "Trust."),
    ("t", "Early people exchanged goods directly without money.", "true", "Barter."),
    ("t", "Barter was always convenient.", "false", "Double coincidence of wants."),
    ("t", "Shells have been used as money in some societies.", "true", "Paragraph C."),
    ("t", "Paper money was introduced before coins.", "false", "After."),
    ("t", "All early coins were made of gold.", "not given", "Not stated."),
    ("g", "Exchanging goods directly is called ___.", ["barter"], "Barter."),
    ("g", "Money must be easy to ___.", ["carry"], "Carry."),
    ("g", "Rulers stamped their ___ on coins.", ["image", "face", "faces"], "Image."),
    ("g", "Notes are accepted because people have ___ in them.", ["trust", "faith", "confidence"], "Trust."),
    ("g", "Today much money exists only in ___ form.", ["digital", "electronic"], "Digital."),
], passage="""The origins of money

A. Before money existed, people obtained what they needed by exchanging goods directly, a system known as barter. A farmer who needed shoes might offer a sack of grain to a shoemaker, and both would be satisfied.

B. However, barter had serious drawbacks. It worked only if each person happened to have what the other wanted. The shoemaker might not need grain that day, and it was often unclear how many sacks of grain a pair of shoes was worth. As trade grew, a better system was needed.

C. Societies therefore began to use particular objects as a common measure of value. In different places and times these included shells, salt, cattle and pieces of metal. To be useful, such an object had to be durable, easy to carry and accepted by everyone.

D. Metal soon proved the most convenient. Pieces of gold and silver were cut to standard weights, and later rulers stamped their image on them to guarantee the amount of metal. These were the first coins, and they made trade across long distances far simpler.

E. Paper money appeared much later, as a promise to pay a certain amount of metal. Eventually this link was cut, and notes were valuable simply because people had trust in the government that issued them. Today much of the world's money exists only in digital form.

F. The writer concludes that, in all its forms, money depends on the shared belief that others will accept it.""", limit="one", what="sentences", minutes=20)
EXTRA[5] = {"reading": [
    [("g", "Quiet road ___ can reduce traffic noise noticeably.", ["surfaces"], "Quiet road surfaces."),
     ("t", "Noisy bars and restaurants can add to complaints at night.", "true", "Paragraph B."),
     ("g", "People who live beside busy roads are more likely to have trouble ___.", ["sleeping"], "Trouble sleeping.")],
    [("g", "Electricity is generally cheaper than ___ per kilometre.", ["fuel"], "Cheaper than fuel."),
     ("t", "Charging an electric car in public is usually quicker than filling a petrol tank.", "false", "It takes much longer."),
     ("g", "An electric car produces no ___.", ["exhaust"], "No exhaust.")]]}
