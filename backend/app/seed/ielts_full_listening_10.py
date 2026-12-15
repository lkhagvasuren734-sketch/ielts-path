"""Full-length Listening, set 10 (original script, ~3,000 words, 40 questions).

Voices: S1 Guide Office (female) + Visitor (male); S2 Organiser (male, British); S3 Prof Adams (female, British), Hugo (male), Lila (female);
S4 Lecturer (male, Australian)."""
from app.seed.ielts_full_reading import ending
from app.seed.ielts_tests_data import gap, mcq, multi

N = 10

S1 = """Guide Office: Good afternoon, Heritage Walks, city tours. How can I help you?
Visitor: Hello. I'm organising a day out for a group of colleagues, and we'd like to book a guided walking tour of the old town. Is that something you can arrange?
Guide Office: Yes, we do private tours for groups. Could I take your name first?
Visitor: Certainly. It's Marcus Lindqvist. L, I, N, D, Q, V, I, S, T.
Guide Office: Thank you, Mr Lindqvist. And the name of your company?
Visitor: It's called Nordic Software. We're a small firm, with an office on Harbour Road.
Guide Office: Lovely. How many people will be in the group?
Visitor: We were thinking of eighteen, but two more colleagues might join us, so perhaps twenty.
Guide Office: For groups of more than fifteen, we normally recommend two guides, so that everyone can hear. It's a small extra charge, of thirty pounds. Which tour were you thinking of? We have three: the Medieval Walk, the Ghost Walk, which is in the evening, and the Hidden Courtyards tour.
Visitor: I'd like the Medieval Walk. Many of my colleagues are interested in history. How long does it take?
Guide Office: About two hours, with a break in the middle. It starts at the cathedral, goes through the market square, and finishes at the old castle walls.
Visitor: That sounds ideal. We were thinking of Saturday the ninth of June. Is that possible?
Guide Office: Let me look at the calendar. The ninth is free in the morning. The only available start time is ten o'clock, because we've got another booking at two.
Visitor: Ten is fine. We could have lunch afterwards.
Guide Office: Yes, there are plenty of restaurants near the castle. In fact, we have an arrangement with one of them, called The Old Mill, which offers our groups a set lunch for fourteen pounds a head. It includes a main course and a dessert.
Visitor: That would be very convenient. Could you book that for us as well?
Guide Office: Yes, but we need to know the number a week in advance, and any special diets.
Visitor: I think two of my colleagues are vegetarian, and one is allergic to nuts. I'll confirm closer to the date.
Guide Office: That's fine. Now, the price. The standard fee for a private group is a hundred and twenty pounds, plus the thirty for the second guide, which makes a hundred and fifty. We also ask for half of this as a deposit.
Visitor: Seventy-five pounds, then. Can I pay by card?
Guide Office: Yes, over the telephone, or via our website. The rest can be paid on the day, in cash or by card.
Visitor: Good. What happens if the weather is bad? It rains a lot in June.
Guide Office: The tours go ahead in all but the most severe weather. We advise people to bring umbrellas and waterproof jackets. If we have to cancel, you'll get a full refund, or you can choose another date.
Visitor: That seems fair. What about access? One of my colleagues has a bad knee, and she can't climb stairs.
Guide Office: The route has a few cobbled streets, but they're flat, and the only steps are at the castle walls, which are optional. The guide can plan the route to avoid them.
Visitor: Excellent. Where do we meet?
Guide Office: Outside the main doors of the cathedral, at a quarter to ten, so that the guides can check the numbers. The guides will be wearing green jackets, and carrying a flag with our logo on it.
Visitor: Wonderful. May I have your telephone number, in case I need to contact you on the day?
Guide Office: Yes, our mobile for the day is oh seven nine, three one, four eight two, six six five. Don't hesitate to ring if you're running late.
Visitor: Thank you. And what's your email address, so that I can send the final numbers?
Guide Office: It's tours at heritagewalks dot com.
Visitor: Perfect. Thank you very much for your help.
Guide Office: You're welcome, Mr Lindqvist. We look forward to seeing you on the ninth."""

S2 = """Good evening, parents and guests, and welcome to the information evening for this summer's Science Adventure Camp. I'm Tim Hargreaves, and I'm the camp organiser. I'll spend the next ten minutes or so describing what the children will do, explaining the daily routine and answering your most common questions. At the end, there'll be time for questions.

The camp is for children aged between ten and fourteen, and it runs for five days, from Monday the fifth of August to Friday the ninth, at the university's science campus. This is the fourth year we've organised it, and it has grown from thirty children in the first year to a hundred and twenty this summer. We had to turn away many applicants, so I'm glad that you all got places.

Let me give you the typical day. Children should arrive between half past eight and nine, and they will be met by our staff at the main gate. The morning session runs from nine until twelve, with a break for fruit and a drink at half past ten. Lunch is from twelve until one, and it's provided: we have a hot meal, with vegetarian choices. If your child has an allergy, please make sure you've told us on the form. The afternoon session is from one until four, and parents can collect the children from four o'clock, in the same place.

Now, the programme. Each day has a different theme. On Monday, the theme is chemistry, and the children will make their own slime, and grow crystals from salt, and, as always, they will carry out a safe explosion in the playground. That one is always the most popular. On Tuesday, it's physics, and the key activity is building and testing a paper rocket. They'll work in teams and measure how far each rocket travels, and then they'll try to improve its design.

On Wednesday, we turn to biology. This is the day when we visit the botanical gardens, where a scientist shows the children some of the strangest plants in the world, including a plant that eats insects. In the afternoon, they work in the laboratory with microscopes, looking at pond water and discovering what's in a single drop. On Thursday, the theme is engineering, and the children design and build a bridge out of spaghetti and marshmallows. It sounds silly, but it teaches the principles of structural design, and the bridges can hold surprising weights.

On Friday, the last day, the children present what they have learned to their parents, in a science fair, from two o'clock. Parents are warmly invited. Every child receives a certificate, and the best project in each age group wins a small prize.

Let me deal with some practical matters. Clothing: children should wear old clothes that they don't mind getting dirty, and flat shoes with closed toes. We provide laboratory coats and safety glasses. Because of the safety regulations, please don't let them wear sandals or flip-flops. They should bring a water bottle, a hat and sunscreen in sunny weather, and a raincoat in case it rains. Mobile phones are allowed, but must be kept in bags during the sessions. We have found that phones are a distraction, and we can't take responsibility if they are lost.

The staff. The camp is led by experienced teachers and by university students in science subjects, who've all been through a police check. There's one adult for every eight children, which is better than the legal requirement. And there's a trained first-aider on site at all times. If a child is unwell, we'll call you immediately, so please make sure that the phone number on the form is correct.

Next, fees. The price of the camp is two hundred and fifty pounds for the week, which includes all materials, lunches and the certificate. For families with more than one child, the second child gets a ten per cent discount. A few bursaries are available for families on low incomes, and if you think that applies to you, please speak to me afterwards, in confidence.

Finally, communication. We'll send a short email each evening, with photographs and a summary of the day's activities, and we'll set up a private social media group for parents. If you need to contact me urgently during the week, my number is on the information sheet. Please don't be shy about calling.

That's all from me. Now, I'd be pleased to take your questions."""

S3 = """Prof Adams: Hugo, Lila, come in. I've read the outline of your research proposal. You want to investigate how students use social media while studying, and whether it affects their grades. It's a topical subject, but let's think about the design. What's your research question?
Hugo: Our question is: do students who use social media while studying get lower marks than those who don't?
Prof Adams: Hmm. That's a clear question, but notice that it assumes that social media use is the cause of lower marks. What if students who are less motivated or less well organised simply spend more time on social media? How would you know?
Lila: We hadn't thought of that. I suppose we could say that we have found a link, but we can't say that one causes the other.
Prof Adams: Exactly. The word to use is correlation. In your report, you should be careful to say that the two things are associated, and not that one produces the other. How were you planning to collect the data?
Hugo: We thought of a questionnaire, which would be sent to about two hundred students in the first-year classes. We'd ask them how many hours a day they spend on social media while studying, and what their grades were in the last exam.
Prof Adams: Think about the second part. People may not remember their marks accurately, or they might not wish to reveal them. Is there a better way?
Lila: We could ask the department for the grades, but we'd need permission, and I think there are privacy rules.
Prof Adams: Yes, you would need ethical approval, and written consent from each of the students, which takes time. Perhaps you should use self-reported grades for the pilot, and describe the limitation honestly. Now, what about the first part of the questionnaire? How will you ask about the hours?
Hugo: We'd offer them a choice of categories, such as less than one hour, one to two hours, and so on.
Prof Adams: That's sensible, as people find it easier to choose from categories than to give an exact figure. But be aware that people usually underestimate how long they spend online. Some researchers use an app that tracks the time automatically, which is more reliable.
Lila: That's interesting. Do you know if there is a free one?
Prof Adams: There are several, and they're built into most smartphones. But your participants would have to agree to share their data, so that may be difficult. You could mention this as a possible improvement for future studies.
Hugo: What about the size of the sample? Is two hundred enough?
Prof Adams: For a student project, it's more than adequate, provided that you get a good response rate. The problem is that with online questionnaires, only about twenty per cent respond. So if you send it to two hundred, you might only receive forty answers.
Lila: Then we should send it to more people.
Prof Adams: I'd suggest at least five hundred. And it helps if you offer a small incentive, such as a draw for a gift voucher, but check with the ethics committee first.
Hugo: Okay. And in the analysis, can we use a graph to show the relationship?
Prof Adams: Yes, a scatter plot would be best, with the hours on one axis and the marks on the other. If there's a relationship, you'll see a pattern. Then you can calculate the correlation coefficient, which gives a number between minus one and plus one.
Lila: Our statistics module covered that, so we can do it.
Prof Adams: Good. One last point. You should include some qualitative data as well. A few short interviews, perhaps, in which students explain in their own words why they use social media while studying. The numbers tell you what is happening, but the interviews can tell you why.
Hugo: That would make it more interesting. Maybe we could do five or six interviews.
Prof Adams: That's a manageable number. Please send me a revised proposal by next Wednesday, and I'll look at it before the ethics committee meets.
Lila: Thank you so much, Professor Adams.
Hugo: Yes, you've given us a lot to think about.
Prof Adams: Good. Don't hesitate to come back if you need further advice."""

S4 = """Good afternoon, everyone. Imagine that you're standing in a field on a clear, moonless night, far from any town. Above you, you can see thousands of stars, and a faint, milky band stretching across the sky, which is our own galaxy. Now consider this: for about a third of humanity, and for around eighty per cent of people living in North America, this sight is no longer possible. The cause is light pollution, and today's lecture is about what it is, what it does and what we can do about it.

Let me start with a definition. Light pollution is the excessive or misdirected use of artificial light at night. It has several forms. The most visible is skyglow, which is the bright haze above cities that you can see from many kilometres away. It's caused by light which is directed upwards, or reflected from the ground, and scattered by dust and moisture in the atmosphere. A second form is glare, which is excessive brightness that causes discomfort, and which can be dangerous for drivers. The third is light trespass, when light shines where it is not wanted, such as a street lamp shining through a bedroom window. And the last is clutter, the confusing groups of bright lights, which we see in commercial areas.

The problem has grown rapidly. Satellite measurements show that the area of the Earth lit by artificial light has increased by about two per cent a year over the last decade, and the brightness of the lights has grown too. The rise of LED lighting has contributed to this. LEDs are very efficient and cheap to run, and so cities have installed far more of them, and the savings in energy have been partly cancelled out. Economists call this a rebound effect. Moreover, many of the LEDs emit a lot of blue light, which scatters more strongly in the atmosphere than the yellow light of the older lamps.

What are the consequences? The first, and the one that astronomers complain about most, is that we're losing the night sky. Professional observatories have to be built in remote places, such as the deserts of Chile, to avoid the glow of the cities. But the effects go much further than astronomy.

Consider wildlife. Many animals have evolved to depend on the natural cycle of light and dark. Migrating birds navigate using the stars and the moon, and every year millions of them are drawn to lit buildings and collide with them. Sea turtle hatchlings, which should crawl towards the brightest horizon, the sea, are instead attracted to the lights of hotels, and travel inland, where they die. Insects, too, are affected. Moths are attracted to lamps, and circle until they're exhausted, which means that fewer are available to pollinate plants at night, and as a result there is less food for bats and other predators.

And what about people? Our bodies have an internal clock, called the circadian rhythm, which controls when we feel sleepy and when we feel alert. This clock is regulated by light, particularly blue light, which suppresses the hormone melatonin, which helps us to sleep. Exposure to bright light at night, from street lamps or from screens, can therefore disturb sleep. Some studies have also reported links between night-time light and a higher risk of certain diseases, including depression and obesity, although the evidence is not conclusive, and more research is needed.

The encouraging news is that, unlike many forms of pollution, light pollution can be reduced quickly, and at little cost. The simplest solution is to use shielded fixtures, which direct the light downwards, where it's needed, and not into the sky. The second is to use lamps with a warmer colour, with less blue light. Third, we can use dimmers and motion sensors, so that lights are bright only when somebody is there, and fourth, we can switch off lights that are not needed, such as those on empty office buildings.

Several places have already introduced measures. Flagstaff, in Arizona, became the world's first International Dark Sky City in two thousand and one, after passing laws on outdoor lighting, and it still has one of the clearest night skies in the country. In France, a law passed in two thousand and thirteen requires shops and offices to turn off their lights between one and seven in the morning. And in Slovenia, a national law limits the amount of light which may be used per inhabitant.

To conclude, light is something we take for granted, yet our use of it has changed the environment in a very short period. We don't have to go back to the dark. We only need to use light more wisely. In next week's lecture, we'll discuss noise pollution. Please read the two articles on the website."""

ACT = [("A", "making slime"), ("B", "building a paper rocket"), ("C", "visiting the botanical gardens"), ("D", "building a spaghetti bridge"), ("E", "a science fair for parents"), ("F", "a trip to a museum")]
OPT5 = lambda *t: list(zip("ABCDE", t))

PARTS = [
    {"title": "Section 1: Booking a walking tour", "title_mn": "1-р хэсэг: Явган аялал захиалах", "minutes": 8, "transcript": S1,
     "voices": {"Guide Office": "en-GB-Chirp3-HD-Leda", "Visitor": "en-GB-Chirp3-HD-Orus"},
     "instructions": "Questions 1-10: Complete the booking form. Write ONE WORD AND/OR A NUMBER for each answer.",
     "instructions_mn": "1-10: Захиалгын маягтыг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ба/эсвэл ТОО бичнэ.",
     "questions": [
         gap(0, "Surname: ______", ["lindqvist"], "Spelled out."),
         gap(0, "Company: Nordic ______", ["software"], "Office on Harbour Road."),
         gap(0, "Number of people: ______", ["20", "twenty"], "Eighteen, perhaps two more."),
         gap(0, "Tour chosen: the ______ Walk", ["medieval"], "Not the Ghost Walk."),
         gap(0, "Date: Saturday ______ June", ["9", "9th", "ninth", "nine"], "Morning only."),
         gap(0, "Start time: ______ a.m.", ["10", "ten", "10.00", "ten o'clock"], "Another booking at two."),
         gap(0, "Set lunch at The Old ______: £14 a head", ["mill"], "Main course and dessert."),
         gap(0, "Total fee: £______ (including second guide)", ["150", "one hundred and fifty", "a hundred and fifty"], "£120 plus £30."),
         gap(0, "Deposit: £______", ["75", "seventy-five", "seventy five"], "Half of the total."),
         gap(0, "Meeting point: outside the main doors of the ______", ["cathedral"], "At a quarter to ten."),
     ]},
    {"title": "Section 2: Science camp information evening", "title_mn": "2-р хэсэг: Шинжлэх ухааны зуслангийн мэдээллийн орой", "minutes": 8, "transcript": S2,
     "voices": {"Organiser": "en-GB-Chirp3-HD-Puck"},
     "instructions": "Questions 11-14: Choose the correct letter, A, B or C.  Questions 15-20: Which activity takes place on each day? Choose the correct letter, A-F (not all letters are needed).",
     "instructions_mn": "11-14: Зөв үсгийг сонгоно уу.  15-20: Өдөр бүр ямар үйл ажиллагаа болох вэ? Зөв үсгийг (A-F) сонгоно уу.",
     "questions": [
         mcq(0, "How many children are attending the camp this year?", [("A", "30"), ("B", "120"), ("C", "250")], "B", "Grown from thirty."),
         mcq(0, "Parents can collect their children at", [("A", "noon"), ("B", "one o'clock"), ("C", "four o'clock")], "C", "At the main gate."),
         mcq(0, "What should children NOT wear?", [("A", "old clothes"), ("B", "sandals"), ("C", "hats")], "B", "Closed-toe shoes only."),
         mcq(0, "The second child from the same family pays", [("A", "10 per cent less"), ("B", "half price"), ("C", "nothing")], "A", "Sibling discount."),
         ending(0, "Monday", ACT, "A", "Chemistry day."),
         ending(0, "Tuesday", ACT, "B", "Physics day."),
         ending(0, "Wednesday", ACT, "C", "Biology day."),
         ending(0, "Thursday", ACT, "D", "Engineering day."),
         ending(0, "Friday", ACT, "E", "Science fair at two o'clock."),
         gap(0, "Mobile phones must be kept in ______ during the sessions.", ["bags", "bag"], "They distract."),
     ]},
    {"title": "Section 3: Research proposal tutorial", "title_mn": "3-р хэсэг: Судалгааны төслийн зөвлөгөө", "minutes": 7, "transcript": S3,
     "voices": {"Prof Adams": "en-GB-Chirp3-HD-Kore", "Hugo": "en-GB-Chirp3-HD-Fenrir", "Lila": "en-GB-Chirp3-HD-Zephyr"},
     "instructions": "Questions 21-23: Choose the correct letter, A, B or C.  Questions 24-25: Choose TWO letters, A-E.  Questions 26-30: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "21-23: Зөв үсгийг сонгоно уу.  24-25: Хоёр үсгийг сонгоно уу.  26-30: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         mcq(0, "What problem does Prof Adams see in the students' research question?", [("A", "It is too long."), ("B", "It assumes social media causes lower marks."), ("C", "It is not about students.")], "B", "Maybe less motivated students use more social media."),
         mcq(0, "Why are self-reported grades a problem?", [("A", "Students may not remember or reveal them accurately."), ("B", "They are always too high."), ("C", "They are illegal.")], "A", "Privacy rules would require consent."),
         mcq(0, "What response rate does Prof Adams expect from online questionnaires?", [("A", "about 20 per cent"), ("B", "about 50 per cent"), ("C", "about 80 per cent")], "A", "Two hundred questionnaires might give forty answers."),
         *multi(0, "n18", "Which TWO ways of improving the study does Prof Adams suggest?",
                OPT5("using an app that tracks time automatically", "offering a small incentive", "asking parents to answer", "using paper forms only", "making the questionnaire much longer"), "AB",
                "An app is more reliable; a draw for a gift voucher helps, if the ethics committee agrees."),
         gap(0, "A link between two things is called a ______.", ["correlation"], "Not cause and effect."),
         gap(0, "The best graph is a ______ plot.", ["scatter"], "Hours against marks."),
         gap(0, "The correlation coefficient is a number between minus one and plus ______.", ["one", "1"], "Statistics module."),
         gap(0, "Short ______ would show why students use social media.", ["interviews", "interview"], "Qualitative data."),
         gap(0, "A revised proposal is due by next ______.", ["wednesday"], "Before the ethics committee meets."),
     ]},
    {"title": "Section 4: Lecture on light pollution", "title_mn": "4-р хэсэг: Гэрлийн бохирдлын тухай лекц", "minutes": 7, "transcript": S4,
     "voices": {"Lecturer": "en-AU-Chirp3-HD-Charon"},
     "instructions": "Questions 31-40: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "31-40: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         gap(0, "The bright haze above cities is called ______.", ["skyglow"], "Light scattered in the atmosphere."),
         gap(0, "______ is excessive brightness that causes discomfort for drivers.", ["glare"], "Second form."),
         gap(0, "Light ______ happens when a street lamp shines into a bedroom.", ["trespass"], "Third form."),
         gap(0, "The lit area of the Earth grows by about two per cent a ______.", ["year"], "Over the last decade."),
         gap(0, "LEDs emit a lot of ______ light, which scatters strongly.", ["blue"], "Unlike older yellow lamps."),
         gap(0, "Sea turtle ______ travel inland towards hotel lights.", ["hatchlings", "hatchling"], "They should crawl to the sea."),
         gap(0, "Blue light suppresses the hormone ______.", ["melatonin"], "Helps us sleep."),
         gap(0, "Shielded fixtures direct light ______.", ["downwards", "downward", "down"], "Not into the sky."),
         gap(0, "Flagstaff became the first International Dark Sky ______.", ["city"], "In 2001."),
         gap(0, "In France, shops must turn off lights between one and ______ in the morning.", ["seven", "7"], "Law from 2013."),
     ]},
]
