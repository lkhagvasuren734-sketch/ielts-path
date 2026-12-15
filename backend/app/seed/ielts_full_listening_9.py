"""Full-length Listening, set 9 (original script, ~3,000 words, 40 questions).

Voices: S1 Consultant (female) + Applicant (male); S2 Officer (female, Australian); S3 Dr Fraser (male, British), Mia (female), Joel (male);
S4 Lecturer (female, British)."""
from app.seed.ielts_full_reading import ending
from app.seed.ielts_tests_data import gap, mcq, multi

N = 9

S1 = """Consultant: Good morning, Brightpath Employment Agency. Sara speaking.
Applicant: Hello. I'm looking for temporary work, and a friend of mine recommended your agency. Could I register over the phone?
Consultant: Yes, of course. I'll need to ask you some questions. What's your full name?
Applicant: It's Andrei Popescu. P, O, P, E, S, C, U.
Consultant: Thank you, Andrei. And are you currently living in the city?
Applicant: Yes, I moved here three months ago, from Romania. I'm staying in Brook Street, number twenty-two, with some friends.
Consultant: Brook Street, twenty-two. And a contact number?
Applicant: My mobile is oh seven four six two, eight one five, nine three oh.
Consultant: Let me check that. Oh seven four six two, eight one five, nine three oh. Is that right?
Applicant: Yes, that's it.
Consultant: Good. What type of work are you looking for?
Applicant: I'd like something in a warehouse, or perhaps in a kitchen. I worked in a restaurant for four years in my own country, first as a dishwasher and then as an assistant cook.
Consultant: That's useful experience. Do you have any certificates, for example in food hygiene?
Applicant: I did a short course in food safety at home, but I don't have the certificate with me. I could ask my family to send it.
Consultant: That would help, as most kitchens ask for a recognised certificate. We can also arrange for you to take a one-day course here, for thirty pounds, and the money is deducted from your first week's pay.
Applicant: That sounds good. I'd like to do that.
Consultant: Now, is your English good enough for work? How would you describe it?
Applicant: I think it's quite good. I can understand most things, and I can speak, although I make mistakes with grammar. I'm doing an evening class twice a week.
Consultant: That's excellent. Do you have a driving licence?
Applicant: Yes, I have a Romanian licence, and I have also driven a forklift truck. I have a certificate for that, and I can show it.
Consultant: That's very valuable for warehouse jobs. Could I ask what days and hours you're able to work?
Applicant: Any day, except Sunday, when I attend church in the morning. I prefer day shifts, but I can work at night if the pay is higher.
Consultant: Night shifts are normally paid twenty per cent more. And how soon could you start?
Applicant: Immediately. I'm free from tomorrow.
Consultant: Right. I have a vacancy at a distribution centre on the industrial estate, for a forklift driver. It's a four-week contract, working from six in the morning until two in the afternoon, Monday to Saturday. The pay is eleven pounds fifty an hour.
Applicant: That's perfect. Is it easy to get there? I don't have a car.
Consultant: There's a bus from the station every thirty minutes, but the first one is at six fifteen, so it's too late for the early shift. The company does run a minibus for its workers, which picks them up at the station at five thirty.
Applicant: That's fine, I can walk to the station.
Consultant: Good. Before you start, you'll need to bring some documents to our office: your passport, proof of your address, and your bank details, so that we can pay you. Do you have a bank account here?
Applicant: Not yet. I'm waiting for an appointment next week.
Consultant: In that case, bring the details as soon as you have them. We can't pay you without them. Could you come to the office tomorrow at nine, to sign the contract and complete the paperwork?
Applicant: Yes, I can. Where is the office?
Consultant: It's at forty-one Market Street, on the first floor, above the bookshop. Ask for me, Sara, at reception.
Applicant: Forty-one Market Street. Thank you very much. Is there anything else I should bring?
Consultant: Wear strong shoes, as safety boots are required in the warehouse, and the company can lend you a pair for the first week. And you will also need a bank holiday calendar, but I'll give you that here.
Applicant: Understood. Thank you for your help.
Consultant: You're welcome, Andrei. See you tomorrow. Goodbye."""

S2 = """Welcome, everyone, and congratulations on arriving. My name is Julia Reyes, and I'm the international student officer. This morning I want to give you an overview of orientation week, explain some important procedures, and tell you about the support available to you. You should all have a copy of the schedule in your welcome pack.

Let me start with the timetable for the week. Today is Monday, and the first thing on the programme is this session. After lunch, there'll be a campus tour in small groups, led by current students. Tomorrow, Tuesday, is registration day, which is essential. You must attend in person, with your passport and your letter of admission, because without registration you won't be able to access the library, the computer system, or your classes. It takes about forty minutes, but queues can be long in the morning, so I'd suggest coming after lunch.

On Wednesday, you'll have the placement test for English, which is compulsory for students whose first language isn't English. It's not an exam that you can pass or fail. The results are simply used to decide whether you'd benefit from extra language support, which is free for the first term. If you score below a certain level, a tutor will contact you to arrange classes.

On Thursday, there's the Societies Fair, in the main hall. Over eighty student clubs will have stands, from chess to climbing, and you can sign up for as many as you like. Most are free, although some charge a small membership fee. I'd advise you to go, because joining a society is the best way to make friends outside your course. Friday is the welcome party, which is held at the student union, and it includes free food and music.

Now, a few essential practical matters. First of all, banking. To open a bank account, you need a letter from the university, which confirms your address. You can collect it from this office, and it takes two working days to prepare. The student union bank, on the ground floor of the union building, offers a free account to all new students, with no monthly fees, and a small overdraft.

Second, health care. As an international student, you're entitled to use the National Health Service, provided that your visa is for more than six months, but you must register with a doctor. The university health centre is on the east side of the campus, and you can register there. You'll need your passport, and you'll be asked to fill in a short form. I strongly recommend that you do this in the first week, rather than waiting until you're ill.

Third, your visa. Please remember that international students are allowed to work part-time during term, up to twenty hours a week, but full time during the holidays. If you're not sure about the conditions, come and see us before you start looking for a job, as working too many hours can cause serious problems with your visa.

Now, some words about accommodation. If you're living in university halls, you should have received your key already, and the staff will help you if there are any problems. If you've found a private flat, be careful. Always read the contract before signing it, and never pay a deposit in cash. If you're uncertain, you can bring the contract to our office, and an adviser will check it for you free of charge.

Finally, support. The university has a counselling service, which is confidential and free. Many students feel homesick or anxious, particularly in the first few weeks, and that's completely normal. Don't wait until things get difficult. You can drop in at any time during office hours, or book an appointment online. We also run a buddy scheme, in which each new international student is paired with a second-year student, who can answer questions and show you around the city. If you'd like a buddy, put your name on the list at the back of this hall as you leave.

Before we finish, I'd like to remind you that our office is open Monday to Friday, from nine to five, and we're located on the second floor of Evans House, next to the library. You can also email us, and we promise to reply within two working days.

Thank you for listening, and I hope you enjoy your first week. Please remember that there's no such thing as a silly question."""

S3 = """Dr Fraser: Mia, Joel, welcome. I've read your business plan for the student enterprise competition. It's about a service that delivers repaired and second-hand textbooks to students at a discount. I like the idea. Tell me about how you've divided the work.
Mia: We agreed at the beginning that Joel would handle the finances, because he's studying accounting, and I'd do the marketing. But in practice, we've been helping each other with everything.
Joel: To be specific, I prepared the budget and the cash-flow forecast, and Mia designed the logo, and wrote the website text. We both did the market research, though. We interviewed about sixty students on campus.
Dr Fraser: And what did you learn?
Mia: That most students buy at least half of their textbooks second-hand, but they find it difficult to locate them. They'd welcome a single place where they could look.
Joel: And that the majority would pay a delivery fee of up to two pounds, so long as the books arrived within two days.
Dr Fraser: That's helpful. Let's look at the finances. How much would you need to start?
Joel: About three thousand pounds. Most of that goes on buying the first stock of books, and the rest on the website and some advertising.
Dr Fraser: Where would the money come from?
Joel: We've applied for a small loan from the student enterprise fund, which gives up to two thousand pounds, and we'll put in five hundred pounds each of our own.
Dr Fraser: That adds up. But I'd like to question your forecast. You assume that you'll sell two hundred books a month from the beginning. Isn't that rather optimistic?
Mia: I thought so, too. I'd prefer to start with a hundred and fifty, and then increase it.
Joel: But we need to cover our costs. At a hundred and fifty, we'd barely break even.
Dr Fraser: It's better to be cautious in a business plan. A bank or an investor will trust a realistic forecast more than a hopeful one. I'd suggest that you show three scenarios: a low, a medium and a high one.
Mia: That's a good idea. We could set it out in a simple table.
Dr Fraser: Now, the competition. Who else is selling second-hand books to students?
Mia: There's an online marketplace, but the books come from private sellers, so the quality is unpredictable, and there's no guarantee. And there's the university bookshop, which sells new books only, at full price.
Dr Fraser: So your advantage is quality and reliability. You should emphasise that. Have you thought about how you'd check the books?
Joel: Each one would be examined, and we'd repair minor damage, such as loose pages. If a book is in poor condition, we wouldn't accept it.
Dr Fraser: That's excellent, and it's a point you could mention in your marketing. Now, risks. What could go wrong?
Mia: The main risk is that universities might switch to digital textbooks, and then there'd be nothing to sell.
Dr Fraser: That's true, and many are moving in that direction. I would not say it is likely to happen quickly, but you should include a plan. For example, you could expand into selling other things, such as calculators or stationery.
Joel: We hadn't thought about that, but it's sensible.
Dr Fraser: One more thing. The presentation to the judges will be only ten minutes, so you have to be very clear about what is special about your idea. Start with the problem, then the solution, and then the numbers.
Mia: We'll rewrite the opening. Thank you, Dr Fraser.
Joel: Yes, thanks. This has been really useful.
Dr Fraser: My pleasure. The final plan must be submitted by the end of next week, so please don't leave it to the last day."""

S4 = """Good morning. Today I want to talk about one of the most important systems on our planet, one that affects the weather, the climate, and even the food on your plate: the circulation of the oceans. I'll first describe how ocean currents work, then explain how they influence climate, and finally ask what might happen to them in the future.

Let me begin with the basics. There are two main types of ocean current. Surface currents are driven mainly by the wind, and they affect only the upper few hundred metres of water. Deep currents, on the other hand, are driven by differences in the density of seawater, which depends on its temperature and its saltiness. Cold, salty water is heavier than warm, fresh water, so it sinks, and this is the engine of a system called the thermohaline circulation. The name comes from two Greek words, one meaning heat and the other meaning salt.

The surface currents form huge circular patterns, called gyres, one in each of the main ocean basins. Because of the rotation of the Earth, they turn clockwise in the Northern Hemisphere, and anticlockwise in the Southern. The best known is the Gulf Stream, which carries warm water from the Gulf of Mexico across the Atlantic towards Europe. It moves at up to two metres per second, and its flow is about a hundred times greater than that of all the rivers in the world combined.

The effect on climate is dramatic. Western Europe is much warmer than other places at the same latitude. For example, Britain is on the same latitude as parts of Canada, where the winters are far colder. The difference is largely due to the Gulf Stream and its extension, the North Atlantic Drift, which bring heat from the tropics. Without it, scientists estimate that average winter temperatures in northern Europe could fall by several degrees.

Now, the deep circulation. In the North Atlantic, the warm surface water travels north, and as it reaches the Arctic region, it cools, and some of it freezes. When seawater freezes, the salt is left behind in the water beneath the ice, which makes it saltier and heavier. This dense water sinks to the ocean floor, and begins a slow journey southwards. It flows along the bottom of the Atlantic, around the southern tip of Africa, and into the Indian and Pacific Oceans, where it gradually warms and rises to the surface again. The complete journey takes about a thousand years. It's often called the global conveyor belt.

Why does this matter? First, the conveyor belt redistributes heat around the planet. Second, it moves nutrients. In certain areas, known as upwelling zones, cold, nutrient-rich water rises from the depths to the surface, and this supports an enormous amount of life. Although these zones cover only a small percentage of the ocean, they produce about a fifth of the world's fish catch. The best known is off the coast of Peru.

Third, there is the phenomenon called El Niño. Every few years, the trade winds in the Pacific weaken, and warm water moves eastwards towards South America. This suppresses upwelling, and the fish disappear from the coast of Peru. It also changes the weather around the world, bringing floods to some regions, and drought to others. It's a clear illustration of how sensitive the system is.

So, what about the future? Some scientists are worried that global warming might weaken the Atlantic circulation. As the Greenland ice sheet melts, it adds large quantities of fresh water to the North Atlantic, and this makes the surface water less salty and therefore less dense, so that it sinks less readily. Observations suggest that the circulation has already slowed down by some fifteen per cent since the middle of the twentieth century, although the data is disputed, and the measurements only extend back a few decades. A complete collapse is considered unlikely this century, but it can't be completely excluded, and the consequences would be severe, with colder winters in Europe, rising sea levels along the American coast, and disruption to the monsoon.

I'd like to end with a word about the research. The ocean is difficult to study, and until recently, our knowledge relied on measurements from ships. Today, we have about four thousand floating robots, called Argo floats, which drift with the currents, dive down to two thousand metres, and send their data by satellite. They have transformed our understanding of the oceans.

Next time, we'll look at the polar regions. Please read the article on sea ice that's on the course website."""

TASKS = [("A", "Mia"), ("B", "Joel"), ("C", "Both Mia and Joel")]
OPT5 = lambda *t: list(zip("ABCDE", t))

PARTS = [
    {"title": "Section 1: Employment agency registration", "title_mn": "1-р хэсэг: Хөдөлмөр эрхлэлтийн агентлагт бүртгүүлэх", "minutes": 8, "transcript": S1,
     "voices": {"Consultant": "en-GB-Chirp3-HD-Kore", "Applicant": "en-GB-Chirp3-HD-Puck"},
     "instructions": "Questions 1-10: Complete the registration form. Write ONE WORD AND/OR A NUMBER for each answer.",
     "instructions_mn": "1-10: Бүртгэлийн маягтыг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ба/эсвэл ТОО бичнэ.",
     "questions": [
         gap(0, "Surname: ______", ["popescu"], "Spelled out."),
         gap(0, "Address: 22 ______ Street", ["brook"], "He shares with friends."),
         gap(0, "Mobile: 07462 815 ______", ["930", "nine three oh", "nine three zero"], "Read back by the consultant."),
         gap(0, "Experience: four years in a ______ (dishwasher, then assistant cook)", ["restaurant"], "In his own country."),
         gap(0, "One-day food hygiene course costs £______", ["30", "thirty"], "Deducted from the first week's pay."),
         gap(0, "Also has a certificate for driving a ______ truck", ["forklift", "fork-lift", "fork lift"], "Valuable for warehouse jobs."),
         gap(0, "Cannot work on ______", ["sunday", "sundays"], "He goes to church."),
         gap(0, "Job: four-week contract, pay £______ an hour", ["11.50", "11.5", "eleven fifty", "eleven pounds fifty"], "Forklift driver."),
         gap(0, "The company minibus picks up workers at the station at ______", ["5.30", "5:30", "five thirty", "half past five", "17.30"], "Before the first bus."),
         gap(0, "Office: 41 Market Street, on the ______ floor, above the bookshop", ["first", "1st"], "Ask for Sara."),
     ]},
    {"title": "Section 2: Orientation week talk", "title_mn": "2-р хэсэг: Танилцах долоо хоногийн яриа", "minutes": 8, "transcript": S2,
     "voices": {"Officer": "en-AU-Chirp3-HD-Leda"},
     "instructions": "Questions 11-15: Choose the correct letter, A, B or C.  Questions 16-20: Complete the notes. Write ONE WORD AND/OR A NUMBER for each answer.",
     "instructions_mn": "11-15: Зөв үсгийг сонгоно уу.  16-20: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ба/эсвэл ТОО бичнэ.",
     "questions": [
         mcq(0, "Why does the speaker advise students to register after lunch?", [("A", "The office is closed in the morning."), ("B", "The queues can be long in the morning."), ("C", "Documents are not ready until then.")], "B", "It takes about forty minutes."),
         mcq(0, "What is the English placement test used for?", [("A", "to decide whether students can stay"), ("B", "to decide who needs extra language support"), ("C", "to choose a course")], "B", "Not a pass or fail exam."),
         mcq(0, "To open a bank account, students need", [("A", "a letter from the university"), ("B", "a visa stamp"), ("C", "a deposit")], "A", "Confirms the address."),
         mcq(0, "International students may work during term for up to", [("A", "10 hours a week"), ("B", "20 hours a week"), ("C", "40 hours a week")], "B", "Full time in holidays."),
         mcq(0, "What does the speaker advise about private flats?", [("A", "Pay the deposit in cash."), ("B", "Sign quickly."), ("C", "Read the contract before signing.")], "C", "An adviser can check it for free."),
         gap(0, "More than ______ student societies will have stands at the fair.", ["80", "eighty"], "Thursday."),
         gap(0, "The student union bank offers an account with no monthly ______.", ["fees", "fee"], "And a small overdraft."),
         gap(0, "The university health centre is on the ______ side of the campus.", ["east"], "Bring a passport."),
         gap(0, "In the buddy scheme, each new student is paired with a ______-year student.", ["second", "2nd"], "To answer questions."),
         gap(0, "The office promises to reply to emails within ______ working days.", ["2", "two"], "Evans House, second floor."),
     ]},
    {"title": "Section 3: Student enterprise tutorial", "title_mn": "3-р хэсэг: Оюутны бизнес төслийн зөвлөгөө", "minutes": 7, "transcript": S3,
     "voices": {"Dr Fraser": "en-GB-Chirp3-HD-Orus", "Mia": "en-GB-Chirp3-HD-Aoede", "Joel": "en-GB-Chirp3-HD-Fenrir"},
     "instructions": "Questions 21-25: Who did each task? Write A for Mia, B for Joel or C for both.  Questions 26-28: Choose the correct letter, A, B or C.  Questions 29-30: Choose TWO letters, A-E.",
     "instructions_mn": "21-25: Даалгавар бүрийг хэн хийсэн бэ? Мия бол A, Жоэл бол B, хоёулаа бол C.  26-28: Зөв үсгийг сонгоно уу.  29-30: Хоёр үсгийг (A-E) сонгоно уу.",
     "questions": [
         ending(0, "Prepared the budget", TASKS, "B", "Joel studies accounting."),
         ending(0, "Designed the logo", TASKS, "A", "Mia."),
         ending(0, "Wrote the website text", TASKS, "A", "Mia."),
         ending(0, "Interviewed students for market research", TASKS, "C", "Both did it."),
         ending(0, "Applied for a loan from the student enterprise fund", TASKS, "C", "We have applied: both."),
         mcq(0, "How much would students pay for delivery?", [("A", "up to £2"), ("B", "up to £5"), ("C", "nothing")], "A", "If the books come within two days."),
         mcq(0, "Dr Fraser advises showing", [("A", "only the best scenario"), ("B", "three scenarios"), ("C", "no forecast")], "B", "Low, medium and high."),
         mcq(0, "The biggest risk the students mention is that universities may", [("A", "close the bookshop"), ("B", "raise prices"), ("C", "switch to digital textbooks")], "C", "Nothing to sell."),
         *multi(0, "n17", "Which TWO advantages over the competition does Dr Fraser identify?",
                OPT5("Quality", "Reliability", "Lowest price", "Largest choice", "Free delivery"), "AB",
                "Quality and reliability."),
     ]},
    {"title": "Section 4: Lecture on ocean currents", "title_mn": "4-р хэсэг: Далайн урсгалын тухай лекц", "minutes": 7, "transcript": S4,
     "voices": {"Lecturer": "en-GB-Chirp3-HD-Zephyr"},
     "instructions": "Questions 31-40: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "31-40: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         gap(0, "Surface currents are driven mainly by the ______.", ["wind"], "Upper few hundred metres."),
         gap(0, "Cold, salty water is ______ than warm, fresh water, so it sinks.", ["heavier", "denser"], "Density."),
         gap(0, "Surface currents form huge circular patterns called ______.", ["gyres", "gyre"], "One in each ocean basin."),
         gap(0, "The Gulf Stream carries warm water from the Gulf of ______ towards Europe.", ["mexico"], "Up to 2 m per second."),
         gap(0, "When seawater freezes, the ______ is left behind.", ["salt"], "It makes water heavier."),
         gap(0, "A complete journey of the conveyor belt takes about a ______ years.", ["thousand", "1000", "1,000"], "Very slow."),
         gap(0, "Upwelling zones produce about a ______ of the world's fish catch.", ["fifth"], "Off the coast of Peru."),
         gap(0, "During El Niño, the trade ______ in the Pacific weaken.", ["winds", "wind"], "Warm water moves east."),
         gap(0, "Melting ice makes the North Atlantic water less ______.", ["salty", "dense"], "So it sinks less readily."),
         gap(0, "Argo ______ drift with the currents and send data by satellite.", ["floats", "float"], "Four thousand robots."),
     ]},
]
