"""Full-length Listening, set 5 (original script, ~3,000 words, 40 questions).

Voices: S1 Agent (female) + Student (male); S2 Librarian (female, British); S3 Dr Okoye (male), Maya (female), Ben (male);
S4 Lecturer (male, Australian)."""
from app.seed.ielts_full_reading import ending
from app.seed.ielts_tests_data import gap, mcq, multi

N = 5

S1 = """Agent: Good morning, Campus Homes, student accommodation. How can I help?
Student: Hello. I'm starting a master's course in September, and I'm looking for somewhere to live. A friend told me you might have rooms available.
Agent: We do have a few left, but they're going quickly. Can I take some details first? What's your name?
Student: It's Tomasz Wisniewski. Wisniewski is W, I, S, N, I, E, W, S, K, I.
Agent: Thank you. And which course will you be studying?
Student: It's Environmental Engineering, at the Faculty of Science.
Agent: Lovely. The science buildings are on the north side of the campus, so you'd probably want something in that area. What sort of room are you looking for?
Student: I'd prefer a room of my own. I lived in a shared room last year, and it was very noisy, so I couldn't study at all.
Agent: We have three kinds. A single room in a shared flat, where you have your own bedroom and share the kitchen and bathroom with four others; a studio, which is self-contained, with its own kitchen; and a twin room, which is the cheapest. I'd guess that the first is the best choice for most students.
Student: What do they cost?
Agent: The shared flat is a hundred and twenty pounds a week, and the studio is a hundred and ninety-five. The twin room is ninety-five, but you'd be sharing a bedroom.
Student: A studio is too expensive, since my budget is about a hundred and thirty a week. I'll go for the shared flat, then.
Agent: Good. Does the price include bills?
Agent: Yes, it includes electricity, water and internet, so there are no extra charges. The only thing you pay for separately is the laundry, which is coin-operated, and costs two pounds fifty per wash.
Student: That's reasonable. How long is the contract?
Agent: It's for fifty-one weeks, from the fifteenth of September until the end of August the following year. That's a standard contract for postgraduate students, since they're usually working through the summer on their dissertations.
Student: Okay. Is it possible to move in earlier? I'm arriving in the country on the tenth, and I don't have anywhere to stay.
Agent: I'm afraid the rooms aren't available before the fifteenth. But we can arrange a temporary room in the hostel for a few nights, at twenty pounds a night.
Student: That's helpful, thank you. I'll think about it. Now, are there any flats near the science buildings?
Agent: There's one in Hawthorn House, which is five minutes' walk from the faculty, and has a lovely view of the park. It's on the third floor, with a lift. It's got a room free right now, in a flat with two girls and two boys.
Student: That sounds ideal. Could I see it before I decide? I'm in the city this Saturday.
Agent: Certainly. We do viewings between ten and four on Saturdays. I'd suggest eleven o'clock, since that's a quiet time. Shall I put you down for that?
Student: Yes, please. At eleven.
Agent: Good. Please bring your passport, because we need to check your identity, and your university offer letter.
Student: I will. And how do I pay the deposit if I decide to take it?
Agent: It's equal to one month's rent, so four hundred and eighty pounds, and you can pay by bank transfer or by credit card. We do not accept cash, I'm afraid.
Student: Understood. Is there a guarantor requirement? A friend told me that international students need someone in the country to sign the contract.
Agent: That used to be the case, but now we have a scheme which allows you to pay the first term in advance instead. If you do that, you don't need a guarantor.
Student: That's good news. Could you send me the details of that scheme?
Agent: Of course. What's your email address?
Student: It's t dot wisniewski at brightmail dot com. B, R, I, G, H, T, M, A, I, L.
Agent: Thank you. I'll send you the information, with directions to the office. We're on Queen's Road, opposite the library.
Student: Perfect. Thanks very much for your help.
Agent: You're welcome, Mr Wisniewski. See you on Saturday."""

S2 = """Good morning, and welcome to the new Central Library. I'm Helen Marsh, the head librarian, and I'd like to give you a short tour of the ground floor, using the plan that you've been given. We're now standing in the entrance hall, at the bottom of the plan, and I'll take you through each of the main areas in turn. We opened to the public only last month, so a lot of local people still don't know where everything is.

Let me begin with the layout. As you come in through the main entrance, you're in the large hall, and directly in front of you is a wide central corridor, which runs from west to east, across the whole width of the building. Most of the rooms open off this corridor, on either side.

The first room I want to mention is directly in front of you, on the far side of the corridor. That's the reference section. It contains the encyclopaedias, the dictionaries and the local history archive. Many of the books here can't be taken out, so if you want to read them, you'll need to do so in the room. It's open to everyone, and the staff on duty will help you to find what you need.

If you turn left, and walk along the corridor towards the west, you'll pass the group study rooms. These are on the north side, next to the reference section, so they're the first rooms on your right. They can be booked by students, for up to two hours at a time, and the booking is done on the website. They're soundproof, so you needn't worry about disturbing other readers. Opposite the group study rooms, on the south side of the corridor, there's the café. It serves coffee, sandwiches and cakes, and, unusually for a library, you're allowed to take your drinks into the corridor, though not into any of the rooms.

Continuing to the end of the corridor on the west side, you'll find the computer suite, in the corner, on your right. It has sixty computers, and you can use them free for an hour a day. If you need longer, you can buy extra time at the desk. Next to the computer suite, on the left, is the staff room, but that's private, so please don't go in. And beyond it, on the south side, are the toilets, which have been designed for people with disabilities too.

Now, if we return to the entrance hall, and this time turn right, towards the east, the first room you reach, on the north side of the corridor, to the right of the reference section, is the silent study room. As the name suggests, no talking is allowed, and mobile phones must be switched off. It has about eighty desks, and it is particularly popular during the exam period, so I'd advise you to come early. Back near the entrance hall, the first room on your right as you head east is used for storage, and it is not open to the public.

At the far east end of the corridor, the last room on your right is the copy and print room. There are four photocopiers, and you can scan documents and send them to your email address. A black and white copy is five pence, and a colour one is twenty pence. You pay with a card that you can buy from the machine by the door, or with your library membership card.

Now a few words about membership. Membership is free for all residents of the city, and all you need is proof of address, for example a bank statement, or a letter from the council. You can borrow up to ten books at a time, for three weeks, and renew them online as many times as you like, provided that nobody else has reserved them. DVDs can be borrowed for one week, and there's a charge of one pound for each. If you return an item late, the fine is ten pence a day for books, up to a maximum of five pounds.

On the first floor, which you reach by the stairs or the lift, you'll find the children's library, the music collection and the local studies room, and a large hall for events. We run a lot of events: story time for toddlers on Wednesday mornings, a book club on the first Thursday of every month, and talks by local writers on some Friday evenings. A calendar is available on our website, and you can pick up a printed copy at the front desk.

The library is open from nine until eight on weekdays, and from ten until four on Saturdays. On Sundays, it's closed, although the café stays open until two. Finally, if you have any suggestions, please put them in the box in the entrance hall. We read them every week, and we'd like this library to be one that is built around the needs of its users.

Thank you very much for your attention. If anyone would like to see the first floor, please follow me to the lift."""

S3 = """Dr Okoye: Hello, Maya, hello, Ben. Take a seat. I understand you wanted to discuss your essay on housing in the Industrial Revolution.
Maya: Yes, Dr Okoye. We've been given the title, 'To what extent did industrialisation make living conditions worse for working people?' and we're not certain how to structure our answer.
Ben: There's so much information that we don't know where to begin. We've read about overcrowding, disease and poor sanitation, and yet some sources say that wages rose, so that people could afford better food.
Dr Okoye: That's precisely the issue that the title raises, and it's why it begins with the words 'to what extent'. It asks you to weigh evidence on both sides, not just to list the problems. Have you made a plan?
Maya: We've written down a list of points, but I'm not sure what order to put them in.
Dr Okoye: Let me suggest a structure. Start with a short introduction in which you define the period and explain what you mean by living conditions. Many students forget to define their terms, and it costs them marks.
Ben: Should we say what the essay will argue?
Dr Okoye: Yes, you should state your overall position right at the beginning, so that the reader knows where you're going. You can change it slightly as you write, but you need something to start with.
Maya: What would the main body look like?
Dr Okoye: I'd suggest three sections. In the first, you describe the negative aspects, such as the overcrowded housing, the lack of clean water and the spread of diseases like cholera. The second section should present the positive aspects, for example higher wages in some industries, cheaper goods, and the new laws about public health. And the third should compare the two.
Ben: So the comparison is the most important part.
Dr Okoye: That's right, and this is where you show your own thinking. Remember that conditions varied enormously between regions and between types of worker. A skilled engineer in a mill town had a very different life from a labourer in a port city.
Maya: We found a good source about Manchester, written in eighteen forty-four, by a young German, Friedrich Engels. He describes the slums in great detail.
Dr Okoye: It's a famous source, but you should handle it with care. Engels was a political writer with a very definite opinion, so you can't treat his account as neutral. You need to say that, and, if possible, compare it with something different, such as official government reports.
Ben: Where can we find those?
Dr Okoye: Many of them are digitised. The Parliamentary Papers are available through the library website, and I'll send you the link. Look in particular at the reports of the nineteenth-century health commissions.
Maya: How many sources should we use altogether?
Dr Okoye: For an essay of two thousand words, I'd expect at least eight, including a mixture of books, articles and primary sources. But quality matters more than quantity. It's better to analyse five carefully than to mention twelve in a superficial way.
Ben: What about statistics? We found a table showing that life expectancy in Liverpool was only about twenty-five in eighteen forty.
Dr Okoye: That's a striking figure, but be careful. The average was lowered by the very high death rate among babies, so it doesn't mean that adults died at twenty-five. You should explain this, because it shows that you understand how the data was produced.
Maya: That's a really good point. I hadn't thought about that.
Dr Okoye: The last section is the conclusion. It shouldn't introduce any new evidence. It should summarise your argument, and give a direct answer to the question, perhaps with a final comment about how far the conclusion applies to the whole country.
Ben: And the deadline is the eighth of May, isn't it?
Dr Okoye: Yes, and I'd advise you to complete a draft a week before, so you have time to revise it. If you'd like me to read it, send it to me by the first of May, and I'll make some comments.
Maya: Thank you so much, Dr Okoye. That's very helpful.
Dr Okoye: You're welcome. Good luck, both of you."""

S4 = """Good morning. Today we're going to look at volcanoes: how they form, why they erupt in different ways, and how scientists try to predict what they will do. I'll begin with the basic geology, then discuss some famous eruptions, and finish with monitoring and the risks to the people who live near them.

Let me start with a simple fact. There are about fifteen hundred potentially active volcanoes on land, and roughly sixty of them erupt each year. Most are found along the edges of the tectonic plates, which are the huge slabs that make up the Earth's crust. The best-known region is the Ring of Fire, a belt around the Pacific Ocean, which contains about three-quarters of all the world's active volcanoes. Here, one plate moves underneath another, a process which is known as subduction. As the lower plate sinks, it melts, and the molten rock, called magma, rises towards the surface.

Not all volcanoes are formed at plate boundaries, however. Some, such as those in Hawaii, lie above a hot spot, a place where a plume of unusually hot rock rises from deep in the mantle. As the plate moves slowly over the hot spot, a chain of volcanic islands is created, with the oldest ones furthest away. That's why the islands in the Hawaiian chain get older as you go northwest.

Now, the style of an eruption depends largely on the magma itself. If it is thin and runny, as it is in Hawaii, the gases escape easily, and the lava flows gently, in rivers. These eruptions are rarely dangerous, and tourists can sometimes watch them from a distance. But if the magma is thick and sticky, which is the case for most volcanoes along subduction zones, the gas cannot escape, and pressure builds up inside, like in a bottle of fizzy drink that has been shaken. When it finally erupts, the explosion can be violent.

Let me give you two examples. In seventy-nine AD, Mount Vesuvius, in Italy, destroyed the Roman towns of Pompeii and Herculaneum. People there did not even know that Vesuvius was a volcano, since it had been quiet for centuries. The main danger was not the lava, as many people think, but a pyroclastic flow, a fast-moving cloud of hot gas and ash, which travels at more than a hundred kilometres an hour and can reach temperatures of several hundred degrees. Nobody could escape from it.

The second example is Krakatoa, in Indonesia, in eighteen eighty-three. The explosion was heard almost five thousand kilometres away, and it's believed to be the loudest sound in recorded history. It also caused huge sea waves, called tsunamis, that killed more than thirty thousand people on nearby islands. And the ash thrown into the atmosphere reduced global temperatures for several years, producing spectacular red sunsets around the world.

So, can we predict eruptions? The honest answer is that we can often tell that a volcano is becoming restless, but it's much harder to say when exactly it will erupt. Scientists use several methods. They listen for small earthquakes, which occur when magma moves under the surface. They measure the ground, using satellites and instruments called tiltmeters, because a volcano often swells as magma collects inside it. And they analyse the gases, especially the amount of sulphur dioxide, which increases before an eruption.

The most successful prediction in history was at Mount Pinatubo, in the Philippines, in nineteen ninety-one. Scientists noticed the warning signs several weeks in advance, and about sixty thousand people were evacuated before the eruption, which was one of the largest of the twentieth century. It is estimated that this saved thousands of lives. But in other cases, there were false alarms, and evacuations that proved unnecessary, which makes people less willing to leave the next time. That's a real dilemma for the authorities.

Finally, a word about the benefits of volcanoes, because they are not only dangerous. Volcanic ash breaks down into very fertile soil, which is why farmers continue to live on the slopes of volcanoes in countries like Indonesia and Italy. Volcanic heat can also be used to generate electricity: in Iceland, about a quarter of the electricity comes from geothermal energy.

Next week, we'll look at earthquakes, and in particular at the reasons why they're even harder to predict than volcanic eruptions. Please read chapter six before the lecture."""

MAP = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 700 440' width='700' height='440' font-family='Arial' font-size='22'>
<rect width='700' height='440' fill='#fff'/>
<g fill='#f4f6fa' stroke='#2c3e50' stroke-width='2'>
<rect x='40' y='40' width='150' height='140'/><rect x='190' y='40' width='150' height='140'/><rect x='340' y='40' width='150' height='140'/><rect x='490' y='40' width='170' height='140'/>
<rect x='40' y='220' width='150' height='140'/><rect x='190' y='220' width='150' height='140'/><rect x='340' y='220' width='150' height='140'/>
<rect x='490' y='220' width='85' height='140'/><rect x='575' y='220' width='85' height='140'/></g>
<rect x='40' y='180' width='620' height='40' fill='#fdf6e3' stroke='#2c3e50' stroke-width='2'/>
<text x='350' y='206' text-anchor='middle' font-size='14' fill='#7f6a2b'>CORRIDOR</text>
<text x='415' y='295' text-anchor='middle' font-size='16' fill='#555'>ENTRANCE HALL</text>
<g font-weight='bold' text-anchor='middle'>
<text x='115' y='118'>A</text><text x='265' y='118'>B</text><text x='415' y='118'>C</text><text x='575' y='118'>D</text>
<text x='115' y='298'>E</text><text x='265' y='298'>F</text><text x='532' y='298'>G</text><text x='617' y='298'>H</text></g>
<polygon points='415,432 400,408 430,408' fill='#c0392b'/><text x='415' y='426' text-anchor='middle' font-size='12' fill='#c0392b' dx='-70'>MAIN ENTRANCE</text>
</svg>"""
PLACES = [(k, k) for k in "ABCDEFGH"]
OPT5 = lambda *t: list(zip("ABCDE", t))

PARTS = [
    {"title": "Section 1: Student accommodation enquiry", "title_mn": "1-р хэсэг: Оюутны байрны лавлагаа", "minutes": 8, "transcript": S1,
     "voices": {"Agent": "en-GB-Chirp3-HD-Aoede", "Student": "en-GB-Chirp3-HD-Fenrir"},
     "instructions": "Questions 1-10: Complete the accommodation form. Write ONE WORD AND/OR A NUMBER for each answer.",
     "instructions_mn": "1-10: Байрны маягтыг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ба/эсвэл ТОО бичнэ.",
     "questions": [
         gap(0, "Surname: ______", ["wisniewski"], "Spelled out."),
         gap(0, "Course: ______ Engineering", ["environmental"], "Faculty of Science."),
         gap(0, "Room type chosen: a single room in a shared ______", ["flat"], "Not a studio or twin room."),
         gap(0, "Weekly rent: £______", ["120", "one hundred and twenty", "a hundred and twenty"], "Studio £195, twin £95."),
         gap(0, "Bills included, except for ______ (£2.50 per wash)", ["laundry"], "Coin-operated."),
         gap(0, "Contract starts on ______ September", ["15", "15th", "fifteenth", "fifteen"], "He arrives on the tenth."),
         gap(0, "Temporary hostel room costs £______ a night", ["20", "twenty"], "For a few nights."),
         gap(0, "Flat in ______ House, five minutes from the faculty", ["hawthorn"], "Third floor with a lift."),
         gap(0, "Viewing on Saturday at ______ a.m.", ["11", "eleven"], "Between ten and four."),
         gap(0, "Deposit: £______ (by bank transfer or card)", ["480", "four hundred and eighty"], "One month's rent."),
     ]},
    {"title": "Section 2: Library tour", "title_mn": "2-р хэсэг: Номын сангийн аялал", "minutes": 8, "transcript": S2,
     "voices": {"Librarian": "en-GB-Chirp3-HD-Kore"}, "figure_svg": MAP,
     "instructions": "Questions 11-14: Choose the correct letter, A, B or C.  Questions 15-20: Label the plan. Choose the correct letter, A-H, next to the rooms.",
     "instructions_mn": "11-14: Зөв үсгийг сонгоно уу.  15-20: Төлөвлөгөөг тэмдэглэнэ үү. Өрөө бүрт зөв үсгийг (A-H) сонгоно уу.",
     "questions": [
         mcq(0, "Which books in the reference section can be taken out?", [("A", "all of them"), ("B", "only the dictionaries"), ("C", "many of them cannot be taken out")], "C", "Many cannot be taken out."),
         mcq(0, "Group study rooms can be booked for", [("A", "one hour"), ("B", "up to two hours"), ("C", "a whole day")], "B", "Booked on the website."),
         mcq(0, "How much time can students use the computers for free each day?", [("A", "30 minutes"), ("B", "an hour"), ("C", "two hours")], "B", "Extra time can be bought."),
         mcq(0, "How long can books be borrowed for?", [("A", "one week"), ("B", "two weeks"), ("C", "three weeks")], "C", "Up to ten books for three weeks."),
         ending(0, "Reference section", PLACES, "C", "Straight ahead, across the corridor."),
         ending(0, "Group study rooms", PLACES, "B", "First on the right to the west, next to the reference section."),
         ending(0, "Café", PLACES, "F", "Opposite the group study rooms."),
         ending(0, "Computer suite", PLACES, "A", "In the north-west corner, at the end of the corridor."),
         ending(0, "Silent study room", PLACES, "D", "To the right of the reference section, on the north side."),
         ending(0, "Copy and print room", PLACES, "H", "At the far east end, on the right."),
     ]},
    {"title": "Section 3: History essay tutorial", "title_mn": "3-р хэсэг: Түүхийн эссений зөвлөгөө", "minutes": 7, "transcript": S3,
     "voices": {"Dr Okoye": "en-GB-Chirp3-HD-Orus", "Maya": "en-GB-Chirp3-HD-Zephyr", "Ben": "en-GB-Chirp3-HD-Fenrir"},
     "instructions": "Questions 21-23: Choose the correct letter, A, B or C.  Questions 24-25: Choose TWO letters, A-E.  Questions 26-30: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "21-23: Зөв үсгийг сонгоно уу.  24-25: Хоёр үсгийг (A-E) сонгоно уу.  26-30: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         mcq(0, "The phrase 'to what extent' in the essay title means students must", [("A", "list the problems"), ("B", "weigh evidence on both sides"), ("C", "agree with the statement")], "B", "Not just list problems."),
         mcq(0, "What does Dr Okoye say about the introduction?", [("A", "It should define key terms."), ("B", "It should be as long as possible."), ("C", "It should avoid stating a position.")], "A", "Many students forget to define terms."),
         mcq(0, "Dr Okoye says that Engels' account of Manchester", [("A", "is completely unreliable"), ("B", "should be compared with official reports"), ("C", "should not be used")], "B", "He was a political writer."),
         *multi(0, "n10", "Which TWO points does Dr Okoye make about the sources?",
                OPT5("At least eight sources are expected.", "Quality matters more than quantity.", "Only books should be used.", "Primary sources must be avoided.", "All the sources must be recent."), "AB",
                "Eight or more, but five carefully analysed are better than twelve superficially."),
         gap(0, "In the second section, students should describe the ______ aspects such as higher wages.", ["positive", "good"], "Improvements."),
         gap(0, "Conditions varied between regions and between types of ______.", ["worker", "workers"], "Skilled engineer or labourer."),
         gap(0, "The low life expectancy figure was lowered by the high death rate among ______.", ["babies", "infants"], "Not adults dying at 25."),
         gap(0, "The conclusion must not introduce any new ______.", ["evidence"], "It summarises the argument."),
         gap(0, "A draft should be sent to Dr Okoye by the first of ______.", ["may"], "Deadline is the eighth of May."),
     ]},
    {"title": "Section 4: Lecture on volcanoes", "title_mn": "4-р хэсэг: Галт уулын тухай лекц", "minutes": 7, "transcript": S4,
     "voices": {"Lecturer": "en-AU-Chirp3-HD-Charon"},
     "instructions": "Questions 31-40: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "31-40: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         gap(0, "Most volcanoes are found along the edges of ______ plates.", ["tectonic"], "Huge slabs of crust."),
         gap(0, "The Ring of Fire surrounds the ______ Ocean.", ["pacific"], "Three-quarters of active volcanoes."),
         gap(0, "Molten rock below the surface is called ______.", ["magma"], "Rises towards the surface."),
         gap(0, "Hawaii lies above a hot ______.", ["spot"], "A plume of hot rock."),
         gap(0, "Thin, runny magma produces eruptions that are rarely ______.", ["dangerous"], "Gas escapes easily."),
         gap(0, "The main danger at Pompeii was a pyroclastic ______.", ["flow"], "A cloud of hot gas and ash."),
         gap(0, "The explosion at Krakatoa caused huge sea waves called ______.", ["tsunamis", "tsunami"], "Killed 30,000."),
         gap(0, "Instruments called ______ measure how much the ground swells.", ["tiltmeters", "tiltmeter"], "Also satellites."),
         gap(0, "The amount of sulphur ______ increases before an eruption.", ["dioxide"], "Gas analysis."),
         gap(0, "In Iceland, about a quarter of electricity comes from ______ energy.", ["geothermal"], "Volcanic heat."),
     ]},
]
