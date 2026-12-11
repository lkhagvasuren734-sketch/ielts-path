"""Extension for sets 6-10: sections 3 and 4 of Listening, a third Reading passage, and extra questions on passages 1 and 2."""
from app.seed.ielts_sets_lib import part

L = {}
R3 = {}
EXTRA = {}

# ================= SET 6 =================
L[6] = [
    part("Section 3: Designing a survey", "3-р хэсэг: Судалгааны асуулга зохиох", [
        ("m", "What is the survey about?", ["student eating habits", "student sleeping habits", "student travel habits"], "A", "Eating habits."),
        ("m", "Why does Hugo want shorter questions?", ["people will answer more quickly", "the printer is expensive", "the tutor asked for it"], "A", "Quicker answers."),
        ("m", "What do they decide about age?", ["ask for exact age", "ask for an age group", "not ask about age"], "B", "Age group."),
        ("m", "How many people do they want in the sample?", ["50", "100", "200"], "B", "100."),
        ("m", "They will give the survey to students", ["in the canteen", "in the library", "online only"], "A", "Canteen."),
        ("m", "What worries Ines about open questions?", ["they take too long to analyse", "people dislike them", "they are too short"], "A", "Analysis."),
        ("m", "What will they do before the survey?", ["test it with friends", "ask the tutor to approve it", "buy prizes"], "A", "Test with friends."),
        ("g", "The questionnaire will have ___ questions.", ["12", "twelve"], "Twelve."),
        ("g", "Each respondent receives a free ___.", ["coffee"], "Coffee."),
        ("g", "They will collect the answers over ___ days.", ["5", "five"], "Five."),
    ], script="""Ines: So, our survey is about student eating habits. Have you thought about the questions, Hugo?
Hugo: Yes. I think we should keep them short, so that people will answer more quickly.
Ines: Good idea. I'd like twelve questions in total. What about age? Shall we ask for exact age?
Hugo: I'd prefer an age group. People don't like giving their exact age.
Ines: Fine. How many people do we need in the sample? I think a hundred would be enough.
Hugo: Agreed. We can give the survey to students in the canteen, because everyone eats there.
Ines: I'm a little worried about open questions, though, because they take too long to analyse.
Hugo: Then let's use mostly multiple choice. And as a thank you, each person gets a free coffee.
Ines: Lovely. We should test the survey with some friends first, and then collect the answers over five days.
Hugo: Perfect.""", minutes=7),
    part("Section 4: The printing press", "4-р хэсэг: Хэвлэх машин", [
        ("g", "Before printing, books were copied by ___.", ["hand"], "By hand."),
        ("g", "Copying a single book could take ___.", ["months", "many months"], "Months."),
        ("g", "The printing press used movable ___.", ["type", "letters"], "Movable type."),
        ("g", "The first printed books were mostly ___.", ["religious", "bibles"], "Religious."),
        ("g", "Books became ___ for ordinary people.", ["affordable", "cheaper", "cheap"], "Affordable."),
        ("g", "Literacy ___ in the following centuries.", ["increased", "rose", "grew"], "Increased."),
        ("g", "Printing allowed ideas to spread ___.", ["quickly", "faster", "widely"], "Quickly."),
        ("g", "Newspapers appeared in the ___ century.", ["seventeenth", "17th"], "Seventeenth."),
        ("g", "Printers helped to standardise ___.", ["spelling"], "Spelling."),
        ("g", "Today digital ___ have changed publishing again.", ["books", "texts", "e-books"], "Digital books."),
    ], script="""Lecturer: Before the invention of printing, books were copied by hand, usually by monks, and copying a single book could take many months. As a result, books were rare and very expensive.
The printing press changed this. It used movable type, which means that individual metal letters could be arranged to make a page and then used again.
The first printed books were mostly religious, but soon other kinds appeared, including medical books and stories. Books became affordable for ordinary people, and in the following centuries literacy increased.
Printing also allowed ideas to spread quickly. A pamphlet could be printed in hundreds of copies in a few days, and newspapers appeared in the seventeenth century.
Another effect was that printers helped to standardise spelling, because they needed to decide on one form of each word.
Today, digital books have changed publishing again, but many people still enjoy the printed page.""", minutes=7),
]
R3[6] = part("Reading Passage 3: Sleep in the animal kingdom", "Унших эх 3: Амьтны ертөнцийн нойр", [
    ("m", "Paragraph B is mainly about", ["how much animals sleep", "bird songs", "hibernation"], "A", "Hours vary."),
    ("m", "Paragraph C is mainly about", ["dolphins sleeping with half the brain", "fish colours", "whale songs"], "A", "Half brain."),
    ("m", "Paragraph D is mainly about", ["why animals need sleep", "how to wake animals", "zoo design"], "A", "Purpose."),
    ("m", "The writer concludes that", ["sleep is essential for all animals", "sleep is a human habit", "only mammals sleep"], "A", "Essential."),
    ("y", "The writer believes all animals sleep for the same length of time.", "no", "Varies."),
    ("y", "The writer thinks dolphins can rest one half of the brain at a time.", "yes", "Paragraph C."),
    ("y", "The writer says sleep helps animals remember what they learn.", "yes", "Paragraph D."),
    ("y", "The writer says elephants sleep more than bats.", "not given", "No comparison given."),
    ("y", "The writer believes scientists fully understand sleep.", "no", "Still mysteries."),
    ("g", "Some bats sleep up to ___ hours a day.", ["twenty", "20"], "Twenty hours."),
    ("g", "Giraffes sleep for only a few ___ each day.", ["hours"], "Hours."),
    ("g", "Dolphins must stay ___ to breathe.", ["alert", "awake"], "Alert."),
    ("g", "Sleep helps the ___ to repair itself.", ["body"], "Body."),
    ("g", "Many ___ about sleep remain.", ["questions", "mysteries"], "Questions."),
], passage="""Sleep in the animal kingdom

A. Sleep is so familiar that we rarely ask why it exists. Yet scientists who study animals have found that almost every species they examine has some form of rest, although its pattern may be very different from ours.

B. The amount of sleep varies enormously. Some bats sleep up to twenty hours a day, while giraffes, which are large and must watch for danger, sleep for only a few hours. Many animals sleep in short periods rather than in one long block, and some lie down only for a few minutes at a time.

C. Dolphins present a special puzzle. They must stay alert in order to breathe, since they have to come to the surface for air. Their solution is to rest one half of the brain at a time, keeping the other half awake so that they can swim, breathe and watch for predators.

D. Why do animals sleep at all? Researchers believe that sleep helps the body to repair itself and the brain to store information that it has learned during the day. Animals that are deprived of sleep find it hard to learn and to defend themselves.

E. In spite of decades of research, many questions about sleep remain. Scientists do not yet know exactly how much sleep different animals need, or why some seem to manage with very little.

F. The writer concludes that sleep is essential for all animals, and that studying it in other species can shed light on our own need for rest.""", limit="one", what="sentences", minutes=20)
EXTRA[6] = {"reading": [
    [("g", "Silk was made in one part of the world and ___ in another.", ["prized"], "Prized."),
     ("t", "Towns that grew around inns on the routes often became rich.", "true", "Paragraph C."),
     ("g", "Religions, languages, inventions and ___ moved along the same roads.", ["stories"], "Stories.")],
    [("g", "Frequent interruptions can reduce productivity by as much as a ___.", ["third"], "A third."),
     ("t", "Simple activities such as walking can be combined with listening or talking.", "true", "Paragraph D."),
     ("g", "Put the phone out of ___.", ["reach"], "Out of reach.")]]}

# ================= SET 7 =================
L[7] = [
    part("Section 3: Learning research skills", "3-р хэсэг: Судалгааны ур чадвар", [
        ("m", "What does the librarian suggest first?", ["using the online catalogue", "asking a lecturer", "visiting the archive"], "A", "Catalogue."),
        ("m", "Why should students avoid relying on one source?", ["it may be biased", "it is too long", "it is expensive"], "A", "Bias."),
        ("m", "What can students do with the reference tool?", ["save sources automatically", "print books", "translate text"], "A", "Save sources."),
        ("m", "Which sources does the librarian say are most reliable?", ["academic journals", "blogs", "social media"], "A", "Journals."),
        ("m", "How long can students borrow books?", ["one week", "three weeks", "two months"], "B", "Three weeks."),
        ("m", "Students who need help should", ["book a meeting", "send a text", "wait in the café"], "A", "Book a meeting."),
        ("m", "What is the librarian's final advice?", ["start early", "work in groups", "use fewer sources"], "A", "Start early."),
        ("g", "The library runs a workshop on ___ every Tuesday.", ["referencing"], "Referencing."),
        ("g", "The librarian recommends keeping a ___ of searches.", ["list", "record", "log"], "A list."),
        ("g", "Meetings can be booked on the library ___.", ["website"], "Website."),
    ], script="""Librarian: Welcome to the session on research skills. Where should you start when you have a new assignment? I suggest the online catalogue. It will show you which books and articles the library has.
It's best not to rely on one source, because it may be biased. Compare several, and prefer academic journals, which are checked by experts, to blogs or social media.
The library has a reference tool that saves your sources automatically, so you don't have to type them. We also run a workshop on referencing every Tuesday.
I recommend keeping a list of your searches, so you can repeat them later.
Books can be borrowed for three weeks. If you need help, you can book a meeting with a librarian on the library website.
My final advice is to start early. Good research takes more time than most students expect.""", minutes=7),
    part("Section 4: Volcanoes and communities", "4-р хэсэг: Галт уул ба нийгэмлэгүүд", [
        ("g", "Volcanic soil is very ___.", ["fertile", "rich"], "Fertile."),
        ("g", "Farmers often settle near ___.", ["volcanoes", "volcano"], "Volcanoes."),
        ("g", "Scientists measure small ___ in the ground.", ["movements", "earthquakes"], "Movements."),
        ("g", "Warning systems use ___ and gas sensors.", ["sirens", "cameras"], "Sirens."),
        ("g", "Communities practise ___ drills.", ["evacuation"], "Evacuation."),
        ("g", "Ash can damage ___ and roofs.", ["crops", "engines"], "Crops."),
        ("g", "Volcanic heat can provide ___ energy.", ["geothermal"], "Geothermal."),
        ("g", "Tourists visit to see ___ landscapes.", ["dramatic", "unusual"], "Dramatic."),
        ("g", "Eruptions are hard to ___.", ["predict"], "Predict."),
        ("g", "The most important step is clear ___ to the public.", ["information", "communication"], "Information."),
    ], script="""Speaker: Today I'd like to explain why millions of people live near active volcanoes. The main reason is that volcanic soil is very fertile, so farmers often settle near volcanoes and grow rich harvests.
Of course, there are risks. Scientists measure small movements in the ground and changes in the gas coming from the crater, but eruptions are hard to predict.
Warning systems use sirens and gas sensors, and communities practise evacuation drills so that everyone knows what to do.
Ash is a danger even far from the volcano, because it can damage crops and roofs.
There are also benefits. Volcanic heat can provide geothermal energy, and tourists visit to see dramatic landscapes, which brings income to local people.
The most important step in reducing risk is clear information to the public, so that people trust the warnings and act on them.""", minutes=7),
]
R3[7] = part("Reading Passage 3: Buildings and climate", "Унших эх 3: Барилга ба уур амьсгал", [
    ("m", "Paragraph B is mainly about", ["traditional designs for hot climates", "modern glass towers", "building costs"], "A", "Traditional hot climate."),
    ("m", "Paragraph C is mainly about", ["designs for cold climates", "air conditioners", "bridges"], "A", "Cold climates."),
    ("m", "Paragraph D is mainly about", ["problems with modern copies", "history of bricks", "city maps"], "A", "Modern problems."),
    ("m", "The writer's main message is that", ["architects can learn from traditional building", "old buildings are always better", "climate is unimportant"], "A", "Learn."),
    ("t", "Thick walls can keep a house cool in hot regions.", "true", "Paragraph B."),
    ("t", "Traditional houses in cold regions have large windows.", "false", "Small windows."),
    ("t", "Courtyards can improve air movement.", "true", "Paragraph B."),
    ("t", "Glass buildings always use less energy.", "false", "Often more."),
    ("t", "Wooden houses are cheaper than stone houses.", "not given", "No comparison."),
    ("g", "In hot regions, houses often have thick ___ walls.", ["mud", "stone"], "Mud."),
    ("g", "A ___ helps air to move through the building.", ["courtyard"], "Courtyard."),
    ("g", "In cold areas, houses have small ___.", ["windows"], "Windows."),
    ("g", "Modern glass buildings need a lot of ___.", ["cooling", "air conditioning", "energy"], "Cooling."),
    ("g", "Architects can ___ from traditional designs.", ["learn"], "Learn."),
], passage="""Buildings and climate

A. Long before electricity, people had to build homes that were comfortable in the climate where they lived. By trial and error, communities developed designs that kept the occupants cool in summer and warm in winter, using only local materials and the shape of the building.

B. In hot regions, traditional houses often have thick walls of mud or stone, which absorb heat slowly during the day and release it at night. Windows are small to keep out the sun, and many homes are built around a courtyard, which gives shade and helps air to move through the building.

C. In cold regions the principles are reversed. Houses are compact, to reduce the surface from which heat can escape, and they have small windows and thick roofs. In some places, animals were kept on the ground floor so that their warmth helped to heat the rooms above.

D. In the twentieth century, many cities adopted a different style, with tall glass towers that look the same everywhere. These buildings can become extremely hot in summer and cold in winter, and so they depend on air conditioning and heating, which use a great deal of energy.

E. In recent years, a growing number of architects have started to look again at traditional methods. New buildings use thick walls, shaded windows and natural ventilation, sometimes together with modern materials.

F. The writer concludes that architects can learn much from traditional designs, because they show how to work with the climate rather than against it.""", limit="one", what="sentences", minutes=20)
EXTRA[7] = {"reading": [
    [("g", "Roughly two thirds of freshwater is frozen in ice caps and ___.", ["glaciers"], "Glaciers."),
     ("t", "Drip irrigation can reduce water use by half.", "true", "Paragraph D."),
     ("g", "Desalination needs large amounts of ___.", ["energy"], "Energy.")],
    [("g", "Many museums run workshops for ___.", ["schools"], "Schools."),
     ("t", "After one museum abolished its fee, most new visitors came from far away.", "false", "From surrounding districts."),
     ("g", "Virtual tours reach people who live far ___.", ["away"], "Away.")]]}

# ================= SET 8 =================
L[8] = [
    part("Section 3: Feedback on an essay", "3-р хэсэг: Эссэний талаарх санал", [
        ("m", "What did the tutor like about the essay?", ["the clear structure", "the long introduction", "the references"], "A", "Structure."),
        ("m", "What was the main weakness?", ["too many examples", "not enough evidence", "poor handwriting"], "B", "Evidence."),
        ("m", "What does the tutor advise about the conclusion?", ["make it shorter", "add a new argument", "repeat the introduction"], "A", "Shorter."),
        ("m", "Which grammar problem did the tutor notice?", ["tenses", "articles", "spelling"], "A", "Tenses."),
        ("m", "How many words was the essay?", ["1,800", "2,200", "2,800"], "B", "2,200."),
        ("m", "What should the student do next?", ["revise and resubmit", "start a new essay", "visit the library"], "A", "Revise."),
        ("m", "When is the new deadline?", ["Tuesday", "Thursday", "Saturday"], "B", "Thursday."),
        ("g", "The essay topic was about the ___ of tourism.", ["impact", "effects"], "Impact."),
        ("g", "The student should add a ___ of recent statistics.", ["table"], "A table."),
        ("g", "The tutor offers an extra meeting on ___.", ["Wednesday"], "Wednesday."),
    ], script="""Tutor: I've read your essay on the impact of tourism, and I'd like to give you some feedback.
Student: Thank you.
Tutor: First, the good points. The structure is clear, and each paragraph has a main idea.
Student: What about the weaknesses?
Tutor: The main problem is that you don't give enough evidence. You make statements, but you rarely support them. I'd suggest adding a table of recent statistics.
Student: All right. Is the conclusion fine?
Tutor: It's too long, so make it shorter. And watch your tenses, because you change from past to present several times.
Student: The essay is about two thousand two hundred words. Is that too long?
Tutor: No, it's fine. Please revise it and resubmit it by Thursday. If you'd like, we can meet on Wednesday for an extra consultation.""", minutes=7),
    part("Section 4: Wind power", "4-р хэсэг: Салхин эрчим хүч", [
        ("g", "Wind turbines turn the movement of air into ___.", ["electricity", "power"], "Electricity."),
        ("g", "The best sites are on ___ or at sea.", ["hills", "coasts"], "Hills."),
        ("g", "A modern turbine can power ___ homes.", ["1,000", "1000", "a thousand", "one thousand"], "A thousand."),
        ("g", "Wind is a ___ source of energy.", ["clean", "renewable"], "Clean."),
        ("g", "Some people dislike the ___ of turbines.", ["noise", "appearance", "look"], "Noise."),
        ("g", "Birds can be ___ by blades.", ["injured", "harmed", "hurt"], "Injured."),
        ("g", "Offshore farms are more ___ to build.", ["expensive", "costly"], "Expensive."),
        ("g", "Wind does not blow ___.", ["constantly", "always", "all the time"], "Constantly."),
        ("g", "Batteries can ___ extra power.", ["store"], "Store."),
        ("g", "Wind provides about ___ per cent of electricity in the country.", ["10", "ten"], "Ten."),
    ], script="""Lecturer: Wind turbines turn the movement of air into electricity. The best sites are on hills or at sea, where the wind is strongest and steadiest.
A modern turbine can power about a thousand homes, and wind is a clean source of energy, because it produces no smoke or carbon dioxide while operating.
Not everyone likes turbines, however. Some people dislike the noise, and birds can be injured by the blades, although careful planning can reduce this.
Offshore wind farms, built in the sea, produce more electricity, but they are more expensive to build and maintain.
A further problem is that wind does not blow constantly. On calm days turbines produce little power, which is why batteries are being developed to store extra power.
At present, wind provides about ten per cent of the country's electricity, and the share is growing quickly.""", minutes=7),
]
R3[8] = part("Reading Passage 3: The growth of cities", "Унших эх 3: Хотуудын өсөлт", [
    ("m", "Paragraph B is mainly about", ["why people move to cities", "city flags", "farming"], "A", "Reasons."),
    ("m", "Paragraph C is mainly about", ["problems of rapid growth", "the history of roads", "tourism"], "A", "Problems."),
    ("m", "Paragraph D is mainly about", ["planned solutions", "city names", "weather"], "A", "Solutions."),
    ("m", "What is the writer's attitude to city growth?", ["it can be managed", "it should be stopped", "it is unimportant"], "A", "Managed."),
    ("y", "The writer believes most people move to cities for better jobs.", "yes", "Jobs."),
    ("y", "The writer thinks fast growth always improves living standards.", "no", "Problems."),
    ("y", "The writer says planning can reduce overcrowding.", "yes", "Paragraph D."),
    ("y", "The writer claims small towns will disappear.", "not given", "Not stated."),
    ("y", "The writer says public transport should be improved.", "yes", "Paragraph D."),
    ("g", "More than half of the world's people now live in ___.", ["cities"], "Cities."),
    ("g", "Rapid growth can lead to a shortage of ___.", ["housing"], "Housing."),
    ("g", "Some people live in informal ___.", ["settlements"], "Settlements."),
    ("g", "Planners can build new ___ around the main city.", ["towns", "suburbs"], "Towns."),
    ("g", "Good public ___ reduces traffic.", ["transport"], "Transport."),
], passage="""The growth of cities

A. Two hundred years ago only a small fraction of the world's population lived in cities. Today more than half do, and the proportion continues to rise. This is one of the most important changes in human history.

B. The main reason is work. Cities offer a wide range of jobs, and wages tend to be higher than in the countryside. Many people move to find better schools and hospitals for their children, and young people are attracted by the opportunities for entertainment and study.

C. However, very rapid growth causes difficulties. Housing becomes scarce and expensive, and in many cities a large number of people have no choice but to live in informal settlements without clean water or proper sanitation. Roads become crowded, and the air becomes polluted.

D. These problems are not inevitable. Cities that plan carefully can build new towns around the main centre, so that population is spread more evenly, and can invest in public transport to reduce the number of cars. Some have also created laws that require developers to include affordable homes in new buildings.

E. Smaller cities can also benefit, if they are well connected, because they offer a lower cost of living and a better balance between work and leisure.

F. The writer concludes that urban growth can be managed, and that the quality of life in the cities of the future will depend on the decisions that governments make today.""", limit="one", what="sentences", minutes=20)
EXTRA[8] = {"reading": [
    [("g", "Trees use the carbon to build wood, leaves and ___.", ["roots"], "Roots."),
     ("t", "Monoculture plantations support more wildlife than natural forests.", "false", "Far less wildlife."),
     ("g", "Large fires have made scientists worry about forests becoming ___ of carbon.", ["sources"], "Sources.")],
    [("g", "Robots do not get tired or ___.", ["bored"], "Bored."),
     ("t", "Injuries have fallen in factories that use robots.", "true", "Paragraph B."),
     ("g", "Older workers may find it hard to start ___.", ["again"], "Start again.")]]}

# ================= SET 9 =================
L[9] = [
    part("Section 3: Planning a field trip", "3-р хэсэг: Хээрийн аялал төлөвлөх", [
        ("m", "Where will the class go?", ["a river valley", "a desert", "a harbour"], "A", "River valley."),
        ("m", "What will the students study?", ["the effects of erosion", "bird migration", "local history"], "A", "Erosion."),
        ("m", "Why will they leave early?", ["to avoid traffic", "to catch the tide", "to have lunch there"], "A", "Avoid traffic."),
        ("m", "What should students bring?", ["waterproof boots", "a camera only", "a tent"], "A", "Boots."),
        ("m", "How will they travel?", ["by coach", "by train", "by bicycle"], "A", "Coach."),
        ("m", "What will be difficult at the site?", ["a steep path", "a cold wind", "a river crossing"], "A", "Steep path."),
        ("m", "What must students hand in afterwards?", ["a field notebook", "a poster", "a photo album"], "A", "Notebook."),
        ("g", "The trip is on ___ the fourteenth.", ["Friday"], "Friday."),
        ("g", "The coach leaves at ___ a.m.", ["7", "seven", "7.00", "7:00"], "Seven."),
        ("g", "Students must bring a packed ___.", ["lunch"], "Lunch."),
    ], script="""Leader: Let's plan the field trip. We're going to a river valley on Friday the fourteenth.
Student: What will we study?
Leader: The effects of erosion. You'll measure the width of the river at several points.
Student: What time do we leave?
Leader: The coach leaves at seven in the morning, early, to avoid the traffic.
Student: What should we bring?
Leader: Waterproof boots are essential, and a packed lunch, because there is no café there.
Student: Will it be a difficult walk?
Leader: There is one steep path near the top, so wear comfortable clothes. Afterwards, each of you must hand in a field notebook with your measurements.
Student: Thank you.""", minutes=7),
    part("Section 4: Glaciers", "4-р хэсэг: Мөсөн гол", [
        ("g", "A glacier is a large mass of ___.", ["ice"], "Ice."),
        ("g", "Glaciers form where snow does not ___.", ["melt"], "Melt."),
        ("g", "They move slowly under their own ___.", ["weight"], "Weight."),
        ("g", "Glaciers shape ___ as they move.", ["valleys", "landscapes"], "Valleys."),
        ("g", "Many rivers are fed by ___ water.", ["meltwater", "melt"], "Meltwater."),
        ("g", "Rising ___ cause glaciers to shrink.", ["temperatures", "temperature"], "Temperatures."),
        ("g", "Melting ice raises ___ levels.", ["sea"], "Sea."),
        ("g", "Scientists measure glaciers using ___.", ["satellites", "satellite"], "Satellites."),
        ("g", "Some communities depend on glaciers for ___.", ["drinking water", "water"], "Water."),
        ("g", "Reducing ___ is the best way to protect glaciers.", ["emissions"], "Emissions."),
    ], script="""Speaker: A glacier is a large mass of ice that forms where snow does not melt, and over many years the snow is compressed into ice. Glaciers move slowly under their own weight.
As they move, they shape valleys, carrying rocks that cut into the land.
Glaciers are also important for people, because many rivers are fed by meltwater. Some communities depend on glaciers for drinking water throughout the dry season.
Unfortunately, rising temperatures are causing glaciers to shrink in many parts of the world. Melting ice also raises sea levels, which threatens coastal cities.
Scientists measure glaciers using satellites, as well as markers on the ice, and the results show a clear decline.
The best way to protect glaciers, experts say, is to reduce emissions of greenhouse gases.""", minutes=7),
]
R3[9] = part("Reading Passage 3: How we recognise faces", "Унших эх 3: Бид нүүрийг хэрхэн таньдаг вэ", [
    ("m", "Paragraph B is mainly about", ["face recognition in babies", "famous portraits", "make-up"], "A", "Babies."),
    ("m", "Paragraph C is mainly about", ["a special brain area", "hair colour", "photographs"], "A", "Brain area."),
    ("m", "Paragraph D is mainly about", ["difficulty with unfamiliar faces", "voices", "names"], "A", "Unfamiliar faces."),
    ("m", "The writer concludes that", ["face recognition is a remarkable ability", "it is easy to copy", "computers are better"], "A", "Remarkable."),
    ("t", "Newborn babies prefer looking at faces.", "true", "Paragraph B."),
    ("t", "Recognising faces uses a specific part of the brain.", "true", "Paragraph C."),
    ("t", "People are equally good at recognising familiar and unfamiliar faces.", "false", "Familiar easier."),
    ("t", "Faces are easier to recognise upside down.", "false", "Harder."),
    ("t", "Men recognise faces better than women.", "not given", "Not stated."),
    ("g", "Babies prefer faces within days of ___.", ["birth"], "Birth."),
    ("g", "A part of the brain is devoted to ___.", ["faces"], "Faces."),
    ("g", "Unfamiliar faces are harder to ___.", ["remember", "match"], "Remember."),
    ("g", "Turning a face ___ makes it harder to recognise.", ["upside down"], "Upside down."),
    ("g", "Security systems use ___ software.", ["recognition", "face"], "Recognition."),
], passage="""How we recognise faces

A. Most of us can recognise thousands of faces and can often identify a friend in a crowd within a fraction of a second. This skill seems effortless, but it depends on complex processes in the brain that scientists are only beginning to understand.

B. The ability appears very early. Within days of birth, babies prefer to look at faces rather than at other patterns, and by the age of a few months they can distinguish their mother from a stranger. This suggests that some part of the skill is present from the start.

C. In adults, a particular part of the brain responds strongly to faces. People who have injuries in this area may lose the ability to recognise faces, even those of close relatives, although they can still see and describe them. This condition shows how specialised the brain is.

D. Recognition is easier for some faces than for others. We are much better at recognising people we know well than at matching photographs of strangers, and we find faces harder to recognise when they are upside down. Experiments show that even police officers sometimes make mistakes when comparing photographs of unfamiliar people.

E. Computer programmes now attempt the same task, and security systems use recognition software at airports. Such programmes can be very accurate, yet they still make errors, particularly with poor lighting.

F. The writer concludes that human face recognition is a remarkable ability, shaped by evolution, which is not easily copied by machines.""", limit="one", what="sentences", minutes=20)
EXTRA[9] = {"reading": [
    [("g", "There are around seven thousand languages spoken in the ___ today.", ["world"], "World."),
     ("t", "Each language holds knowledge about the local environment.", "true", "Paragraph C."),
     ("g", "Mobile apps and online ___ let young people learn at home.", ["videos"], "Videos.")],
    [("g", "New collections arrive every few ___.", ["weeks"], "Weeks."),
     ("t", "Workers in all fast fashion factories earn high wages.", "false", "Some are paid very little."),
     ("g", "Most discarded clothes end up in ___.", ["landfill"], "Landfill.")]]}

# ================= SET 10 =================
L[10] = [
    part("Section 3: Rehearsing a presentation", "3-р хэсэг: Илтгэлийн бэлтгэл", [
        ("m", "How long is the presentation?", ["ten minutes", "fifteen minutes", "twenty minutes"], "B", "Fifteen."),
        ("m", "What did Sara think about the opening?", ["it was too slow", "it was interesting", "it was too short"], "A", "Too slow."),
        ("m", "What does Ben suggest for the opening?", ["start with a question", "start with a joke", "start with a quotation"], "A", "A question."),
        ("m", "What was wrong with the slides?", ["too much text", "poor colours", "no pictures"], "A", "Too much text."),
        ("m", "What should Sara do with her notes?", ["use cards", "read from paper", "memorise everything"], "A", "Cards."),
        ("m", "What does Ben say about her speed?", ["too fast", "too slow", "just right"], "A", "Too fast."),
        ("m", "When is the real presentation?", ["Monday", "Tuesday", "Friday"], "B", "Tuesday."),
        ("g", "Sara's topic is the history of ___.", ["maps"], "Maps."),
        ("g", "The slides should have no more than ___ lines.", ["5", "five"], "Five."),
        ("g", "She will practise again on ___.", ["Sunday"], "Sunday."),
    ], script="""Ben: That was good, Sara. Shall I give you some feedback on your presentation about the history of maps?
Sara: Please.
Ben: It's fifteen minutes, which is the right length. But I thought the opening was too slow.
Sara: What do you suggest?
Ben: Start with a question, such as, how did people find their way before satellites?
Sara: Good idea. What about the slides?
Ben: There was too much text. Try to have no more than five lines on each.
Sara: And my notes?
Ben: Use cards instead of reading from paper. And you spoke a bit too fast, so slow down.
Sara: Okay. The real presentation is on Tuesday, so I'll practise again on Sunday.""", minutes=7),
    part("Section 4: The history of maps", "4-р хэсэг: Газрын зургийн түүх", [
        ("g", "The earliest maps were drawn on ___.", ["clay", "stone"], "Clay."),
        ("g", "Sailors used maps to cross the ___.", ["ocean", "sea", "oceans"], "Oceans."),
        ("g", "Early maps often showed ___ monsters.", ["sea"], "Sea monsters."),
        ("g", "Printing made maps ___.", ["cheaper", "widely available", "common"], "Cheaper."),
        ("g", "Accurate maps need exact ___.", ["measurements", "measurement"], "Measurements."),
        ("g", "Aircraft later took ___ photographs.", ["aerial"], "Aerial."),
        ("g", "Satellites can show the Earth in great ___.", ["detail"], "Detail."),
        ("g", "Digital maps update in ___ time.", ["real"], "Real."),
        ("g", "Many people now use maps on their ___.", ["phones", "phone", "smartphones"], "Phones."),
        ("g", "Maps also record ___ boundaries.", ["political", "national"], "Political."),
    ], script="""Lecturer: The earliest maps were drawn on clay or stone thousands of years ago, and they showed local areas, such as farms and villages.
As trade grew, sailors needed maps to cross the oceans. Early sea charts were often inaccurate and showed sea monsters in unknown waters.
The invention of printing made maps cheaper, so many more people could own them.
Accurate maps need exact measurements, and for centuries surveyors measured distances on foot. Later, aircraft took aerial photographs, and satellites can now show the Earth in great detail.
Digital maps update in real time, showing traffic and weather, and many people now use maps on their phones every day.
Maps also record political boundaries, and for this reason they have always been connected with power.""", minutes=7),
]
R3[10] = part("Reading Passage 3: Music and the brain", "Унших эх 3: Хөгжим ба тархи", [
    ("m", "Paragraph B is mainly about", ["how music affects mood", "instrument prices", "concert halls"], "A", "Mood."),
    ("m", "Paragraph C is mainly about", ["learning an instrument", "radio history", "singing contests"], "A", "Learning instrument."),
    ("m", "Paragraph D is mainly about", ["music in therapy", "dance", "volume"], "A", "Therapy."),
    ("m", "The writer concludes that", ["music has benefits beyond enjoyment", "music is only entertainment", "children should avoid music"], "A", "Benefits."),
    ("y", "The writer believes music can change the way people feel.", "yes", "Mood."),
    ("y", "The writer thinks learning an instrument improves memory.", "yes", "Paragraph C."),
    ("y", "The writer says everyone should learn the piano.", "not given", "No."),
    ("y", "The writer says music has no medical uses.", "no", "Therapy."),
    ("y", "The writer feels schools should reduce music lessons.", "no", "Benefit."),
    ("g", "Fast music can make people feel more ___.", ["energetic", "active"], "Energetic."),
    ("g", "Learning an instrument uses both hands and ___.", ["ears", "eyes"], "Ears."),
    ("g", "Children who study music often have better ___.", ["memory", "concentration"], "Memory."),
    ("g", "Music therapy helps people with ___.", ["stress", "anxiety"], "Stress."),
    ("g", "Some patients recall songs even when they forget ___.", ["names", "faces"], "Names."),
], passage="""Music and the brain

A. Music is found in every known human culture, and people spend a great deal of time and money on it. Researchers have long wondered why, and recent studies of the brain suggest that music has effects that go beyond simple enjoyment.

B. One of the clearest effects is on mood. Fast, loud music can make people feel more energetic, which is why it is often played in gyms, while slow, quiet music helps people to relax. Many people choose music to match their feelings or to change them after a difficult day.

C. Learning to play an instrument seems to bring further benefits. It uses both hands, the ears and the eyes at the same time, and demands attention and practice. Studies have found that children who study music often have better memory and concentration, although it is not clear whether music alone is responsible.

D. Music is also used in medicine. In music therapy, patients listen to or make music in order to reduce stress and pain. Some elderly patients who have forgotten the names of their family can still remember songs from their youth, and singing together can lift their spirits.

E. Not all the evidence is equally strong, and scientists continue to debate how much of the improvement comes from music itself and how much from the discipline and social contact that go with it.

F. The writer concludes that music has benefits beyond enjoyment, and that it deserves a secure place in schools and hospitals.""", limit="one", what="sentences", minutes=20)
EXTRA[10] = {"reading": [
    [("g", "Pedals were fixed to the ___ wheel.", ["front"], "Front."),
     ("t", "Pneumatic tyres made the ride smoother.", "true", "Paragraph C."),
     ("g", "For many working people the bicycle was the first affordable form of personal ___.", ["transport"], "Transport.")],
    [("g", "Learners who receive clear ___ on their mistakes usually improve faster.", ["feedback"], "Feedback."),
     ("t", "Most students praised for intelligence chose the harder puzzle.", "false", "Those praised for effort did."),
     ("g", "Teachers can create a classroom in which students feel ___ to try and fail.", ["safe"], "Safe.")]]}
