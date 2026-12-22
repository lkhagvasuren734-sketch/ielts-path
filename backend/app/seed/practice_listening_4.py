"""IELTS Practice, Practice Test 4: Listening (original script, 40 questions).

Voices: S1 Volunteer (female, British) + Donor (male); S2 Trainer (male, British); S3 Hannah (female), Joel (male), Dr Reeve (female);
S4 Lecturer (male, Australian)."""
from app.seed.ielts_full_reading import ending
from app.seed.ielts_tests_data import gap, mcq

S1 = """Volunteer: Good morning, Second Home Furniture. Can I help you?
Donor: Yes, hello. I've got some furniture I'd like to give away, and I heard that you're a charity that collects things.
Volunteer: That's right. We pass furniture on to families who can't afford to buy it. Have you given us anything before?
Donor: No, this is the first time.
Volunteer: Then I'll take your details, if I may. What's your name?
Donor: Frank Castleton. C, A, S, T, L, E, T, O, N.
Volunteer: Thank you, Mr Castleton. And the address?
Donor: It's fifty-two, Orchard Avenue.
Volunteer: Fifty-two, Orchard Avenue. Is that a house or a flat?
Donor: It's a house, and there's no problem with parking.
Volunteer: Lovely. And can I have the postcode?
Donor: Yes, it's B, R, seven, four, L, K.
Volunteer: Thank you. Now, what would you like to give us?
Donor: Well, the main thing is a sofa. We've bought a new one, but the old one's still in very good condition.
Volunteer: What colour is it?
Donor: Dark green. It seats three people.
Volunteer: And does it have a fire safety label? It's usually underneath the cushions. I'm afraid we're not allowed to take it if it hasn't got one.
Donor: Yes, I read that on your website, so I checked. It's got the label.
Volunteer: Wonderful. Anything else?
Donor: There's a bookcase. It's quite tall, about two metres. There's one shelf missing, but you could easily replace it.
Volunteer: That's no trouble. We've got a workshop where volunteers repair things.
Donor: Oh, good. I've also got a fridge. Do you take those?
Volunteer: We used to, but we don't have anyone who can test electrical goods at the moment, so we'll have to say no to that. The council will pick it up, though, if you ring them.
Donor: Right, I'll do that. What about a desk? My daughter's left home, and she doesn't need it any more.
Volunteer: Yes, please! Desks are what we need more than anything else. So many children have nowhere to do their homework.
Donor: I'm glad it'll be useful. And there's a box of kitchen things, plates and saucepans and so on.
Volunteer: We'd be happy to have the plates. We've got more saucepans than we know what to do with, to be honest.
Donor: OK, just the plates, then.
Volunteer: Now, let's find a day for the collection. Our van's in your area on Tuesdays and Fridays.
Donor: Tuesday's no good, I'm at work. Friday would be better.
Volunteer: This Friday's full, I'm afraid. How about the one after? That's the twenty-third.
Donor: Friday the twenty-third. Yes, that's fine. What time?
Volunteer: I can't give you an exact time, but it'll be in the afternoon, between one and four. The driver will ring you half an hour before he arrives.
Donor: That's helpful. My number's oh seven seven double oh, nine one three, five two eight.
Volunteer: Oh seven seven double oh, nine one three, five two eight. Got it. Could you make sure that everything's downstairs? Our drivers aren't insured to carry things down the stairs.
Donor: The desk's in a bedroom, but my neighbour will help me to bring it down. Shall I put it all in the garage?
Volunteer: The garage would be perfect, because then it'll stay dry.
Donor: Good. Is there anything to pay?
Volunteer: No, the service is free. Some people like to make a small gift towards the cost of the petrol, but it's entirely up to you.
Donor: I'd be happy to give ten pounds.
Volunteer: That's very kind of you. You can give it to the driver.
Donor: And, actually, I've just retired, so I've got some time on my hands. Do you need any help?
Volunteer: We're always looking for people! What sort of thing do you enjoy doing?
Donor: Well, I was an accountant, but I'd rather do something practical. I'm quite good at painting.
Volunteer: Then you'd love the workshop. They're there on Wednesday mornings. Why don't you come along and meet everybody? Ask for Gloria, she's in charge of it.
Donor: Gloria. I'll do that. Thanks very much.
Volunteer: Thank you, Mr Castleton. We'll see you soon, I hope."""

S2 = """Good morning, everyone, and welcome to Wonderland Park. I'm Steve Marlow, and I'll be looking after you this morning. I know that a first day can be a bit overwhelming, so I'll try not to give you too much information at once. I'll start with a few general points, and then I'll explain the different departments, because you'll be spending some time in all of them during your first month.

The park opened in nineteen seventy-nine, when it was just a small zoo with a miniature railway. The animals went to a new home in the nineties, and the first big ride was built two years later. These days we get about nine hundred thousand visitors a year. But what we're proudest of isn't the number of people who come. It's the number who come back. Seven out of ten of our visitors have been here before, and when we ask them why, they hardly ever mention the rides. They talk about how friendly the staff were. So that's you. You're the reason that people return.

Let me go through some rules. You must be here fifteen minutes before your shift starts, so that you've got time to change. You'll be given two uniforms today, and you're expected to wash them yourselves. If one gets damaged, take it to the office and they'll replace it free of charge. Black shoes, please, and no trainers. I know they're comfortable, but it's a matter of safety.

As for your phones, please leave them in your locker. If a visitor sees you looking at your phone, it gives the impression that you're not interested. If your family needs to get hold of you in an emergency, they can ring the main office, and we'll find you straight away.

You get half an hour for lunch, and there's a staff canteen behind the theatre. It's cheap, and the food's not bad. You also get a discount of twenty per cent in the park's shops, and after three months you'll receive four free tickets for your family. That's something new this year, and people are very pleased about it.

Now, the most important thing of all. If a child is lost, stay with them. Don't walk around looking for the parents. Call the control room on your radio, stay exactly where you are, and somebody will come to you. In my experience, most parents turn up within five minutes, as long as the child doesn't move.

Right, now for the departments, and what you can expect in each of them.

First, rides. You won't be operating anything to begin with. You'll be checking that children are tall enough, and helping people in and out of their seats. You have to say the same words hundreds of times a day, and I won't pretend that it's exciting. The secret is to remember that it's the first time for the person in front of you.

Next, food and drink. It's hot, it's noisy, and between twelve and two you won't have a moment to think. But when I ask people at the end of the season which team they enjoyed most, this is the one they usually name. They become such good friends that some of them still meet up years later.

Then there's the gift shop. You'll need to be good with numbers, since you'll be handling a lot of money. The busiest time is the last hour of the day, when everybody wants to buy something on their way out. So if you're working there, you can't expect to leave early.

After that, guest services. That's the office by the main gate, where people come when something's gone wrong. You may have to deal with visitors who are angry, and it's not always our fault. We'll give you a special half-day course on how to stay calm, before you start.

Gardens is a department that people often forget. We've got thirty thousand plants, and they need looking after. You'll start at six in the morning, because most of the work has to be done before the visitors arrive. On the other hand, you'll be finished by two.

And lastly, entertainment. That's the parade and the shows. You might be asked to wear a costume and be a bear or a rabbit. It's great fun, but it gets incredibly hot inside, so nobody's allowed to do it for more than twenty minutes at a time.

OK, that's enough from me. Let's go and collect your uniforms, and then I'll take you on a tour."""

S3 = """Dr Reeve: Come in, Hannah, Joel. Now, this is your case study on outdoor learning, isn't it? You spent some time in a school.
Hannah: Yes, two weeks at Hillside Primary. They take the children into the woods one day a week, whatever the weather.
Dr Reeve: And what were your expectations before you went?
Joel: To be honest, I thought it would be chaos. I imagined children running about all over the place, and the teachers shouting. But it was calmer than the classroom.
Hannah: I'd worked at a summer camp, so I wasn't surprised by that. What I hadn't expected was how much planning there was. The teachers had prepared every activity in detail.
Dr Reeve: Yes, people often assume that it's just playing. So what did you actually do there?
Hannah: We watched, mainly, and we made notes. We each followed the same four children, both in the woods and in the classroom, so that we could compare them.
Dr Reeve: Four's a small number.
Joel: We know. We'd thought about doing a questionnaire with the whole class, but they're only six years old. The teacher warned us that they'd just tick whatever they thought we wanted.
Dr Reeve: She was quite right. So, what did you find?
Hannah: The clearest result was to do with language. In the classroom, one of the boys hardly spoke. He's quite shy. But in the woods he never stopped talking. He was explaining to everybody how to build a shelter.
Joel: And they all used longer sentences outside. I think it's because they had to solve real problems together.
Dr Reeve: That's a very nice finding. Did you record what they said?
Joel: We weren't allowed to make recordings, because the parents hadn't given permission. But we wrote down as much as we could.
Dr Reeve: Good. You should explain that in your report. What about the difficulties? There must have been some.
Hannah: Well, everybody imagines it's the weather. But the children didn't mind the rain at all, they had proper clothes. The real problem was time. It takes half an hour to get there and another half an hour to get back, and that's an hour less for reading and maths.
Joel: Some of the parents were worried about that, too.
Dr Reeve: And how did the head teacher answer them?
Joel: She showed them the results of the last three years. The children's marks hadn't gone down. In fact, they'd gone up a little in science.
Dr Reeve: I'd be careful with that, though. The school has had a new science teacher during that period, so you can't be sure what caused it.
Joel: Oh, we didn't know that. We'd better say so, then.
Dr Reeve: Yes. Now, how does all this connect with what you've read?
Hannah: We've read a lot about Denmark and Norway, where this started. But there's a big difference, because there the children are outdoors nearly every day, and not just once a week.
Dr Reeve: That's an important point. A lot of writers compare the two as if they were the same thing. If you mention it, you'll show that you've read critically. Now, the report. What are you worried about?
Hannah: The length. We've got four thousand words, and the limit's three thousand.
Dr Reeve: Then let me make some suggestions. Your description of the school is far too long. I know that it's a lovely place, but I don't need to know the colour of the doors.
Joel: That was me, sorry.
Dr Reeve: And I'd move your notes on each child to the end, and put them in a table. It'll be much easier to read, and it won't count towards the total.
Hannah: That'd save about six hundred words. Great.
Dr Reeve: What you do need to add is something on safety. Every school that reads this will want to know about it. How many adults were there, for example?
Hannah: There was one for every six children, and they'd all done a course in first aid.
Dr Reeve: Put that in. And did anybody get hurt while you were there?
Joel: One girl cut her finger with a knife, but it wasn't serious. She was very proud of the bandage.
Dr Reeve: Then mention it, honestly. You might also add that more accidents happen in the playground than in the woods. There's a good study on that from Scotland. I'll send you the link.
Hannah: Thank you. And should we include photographs?
Dr Reeve: Only if you can't see the children's faces. A picture of the shelter would be nice.
Joel: We've got one of those.
Dr Reeve: Perfect. Then hand in your final version by the thirtieth, and don't forget that you both have to sign the front page."""

S4 = """Good morning. I'd like you to do something for me. Without looking at your watch or your phone, try to guess what time it is. I expect that most of you were right to within a few minutes. That would've been quite impossible for someone living a thousand years ago, and it wouldn't have occurred to them that it mattered. Today I'm going to look at how we came to measure time so precisely, and how this has changed the way that we live.

The earliest device was simply a stick in the ground. As the sun moved, so did its shadow, and by about fifteen hundred BC the Egyptians were using small sundials that could be carried around. They divided the day into twelve parts, but because these were measured from sunrise to sunset, an hour in summer was longer than an hour in winter. And of course, a sundial is of no use at night, or when the sky's covered with cloud. For those occasions people used water clocks. In the simplest type, water dripped slowly out of a bowl with a small hole in it, and marks on the inside showed how much time had gone by. In the law courts of ancient Athens, these were used to make sure that each speaker had the same amount of time.

The first mechanical clocks appeared in Europe towards the end of the thirteenth century. They were driven by a heavy weight on a rope, and they were found mainly in monasteries, since monks had to pray at fixed times of day and night. These early clocks had no hands. They simply rang a bell. In fact, the English word "clock" is related to words in other languages that mean a bell. And they weren't at all accurate. They could be wrong by as much as fifteen minutes a day, so someone had to correct them regularly, using a sundial.

The great improvement came in sixteen fifty-six, when the Dutch scientist Christiaan Huygens built the first clock with a pendulum. Galileo had noticed, many years earlier, that a hanging object swings backwards and forwards at a regular rate, but he died before he could make use of the idea. With the pendulum, the error was reduced from fifteen minutes a day to about fifteen seconds. For the first time, it made sense to add a minute hand.

A pendulum, however, doesn't work on a moving ship, and that was where accurate time was needed most. To know how far east or west they are, sailors have to compare the local time with the time at home. Without a reliable clock, they could only guess, and many ships were lost as a result. In seventeen fourteen the British government offered a huge prize to anyone who could solve the problem. It was finally won by John Harrison, who wasn't a scientist at all. He was a carpenter who'd taught himself to make clocks. He spent more than thirty years on the task, and his fourth model, which looked like a large pocket watch, lost only five seconds on a voyage to Jamaica.

Until the nineteenth century, each town kept its own time, according to the sun. When it was noon in London, it was about ten minutes to twelve in Bristol, and nobody minded. It was the railways that changed this. It's impossible to write a timetable if every station has a different time, and it can be dangerous, too, when two trains are using the same track. So in eighteen forty the Great Western Railway began to use London time at all its stations, and the rest of the country gradually followed. Some towns resisted. In Bristol, you can still see a clock with two minute hands, one for local time and one for London.

What did all this do to people? Historians have argued that it created a new attitude to work. A farmer worked until a job was finished. A factory worker was paid by the hour, and time became something that could be saved, wasted or stolen. Workers often suspected that their employers were cheating them by putting the clock back, and in some factories they weren't allowed to bring in a watch of their own.

Today's atomic clocks are so exact that the best of them wouldn't lose a second in the entire age of the universe. You might ask who needs that. The answer is that you do, whenever you use your phone to find your way. The system depends on measuring how long it takes for a signal to reach you from several satellites, and an error of a millionth of a second would put you in the wrong place by three hundred metres.

I'll finish with a question for the seminar. We've become extremely good at measuring time. Has that given us more of it, or less? Please read chapter six before Thursday."""

DEPT = [("A", "Staff become close friends."), ("B", "Special training is given first."), ("C", "The work is repetitive."), ("D", "It is only for experienced staff."),
        ("E", "Staff start very early."), ("F", "The time spent on one task is limited."), ("G", "The end of the day is the busiest time.")]

PARTS = [
    {"title": "Section 1: Giving furniture to charity", "title_mn": "1-р хэсэг: Тавилга хандивлах", "minutes": 8, "transcript": S1,
     "voices": {"Volunteer": "en-GB-Chirp3-HD-Leda", "Donor": "en-GB-Chirp3-HD-Orus"},
     "instructions": "Questions 1-10: Complete the form. Write ONE WORD AND/OR A NUMBER for each answer.",
     "instructions_mn": "1-10: Маягтыг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ба/эсвэл ТОО бичнэ.",
     "questions": [
         gap(0, "Name: Frank ______", ["castleton"], "He spells it: C-A-S-T-L-E-T-O-N."),
         gap(0, "Address: 52 ______ Avenue", ["orchard"], "Fifty-two, Orchard Avenue."),
         gap(0, "First item: a green ______", ["sofa"], "It seats three people and has a fire safety label."),
         gap(0, "Second item: a bookcase with one ______ missing", ["shelf"], "There is one shelf missing."),
         gap(0, "Item that cannot be accepted: a ______", ["fridge", "refrigerator"], "Nobody can test electrical goods at the moment."),
         gap(0, "Third item, which the charity needs most: a ______", ["desk"], "Many children have nowhere to do their homework."),
         gap(0, "Kitchen items to be collected: ______ only", ["plates"], "The charity already has too many saucepans."),
         gap(0, "Collection date: Friday ______", ["23", "23rd", "twenty-third", "the 23rd", "the twenty-third"], "This Friday is full, so it is the one after."),
         gap(0, "Leave the furniture: in the ______", ["garage"], "It will stay dry there."),
         gap(0, "Volunteer work: visit the workshop on ______ morning", ["wednesday", "wednesdays"], "He should ask for Gloria."),
     ]},
    {"title": "Section 2: Training day at a theme park", "title_mn": "2-р хэсэг: Зугаа цэнгэлийн паркийн сургалт", "minutes": 8, "transcript": S2,
     "voices": {"Trainer": "en-GB-Chirp3-HD-Puck"},
     "instructions": "Questions 11-14: Choose the correct letter, A, B or C.  Questions 15-20: What does the speaker say about each department? Choose the correct letter, A-G (one letter is not needed).",
     "instructions_mn": "11-14: Зөв үсгийг (A, B эсвэл C) сонгоно уу.  15-20: Илтгэгч хэлтэс бүрийн талаар юу хэлж байна вэ? Зөв үсгийг (A-G) сонгоно уу. Нэг үсэг илүү.",
     "questions": [
         mcq(0, "According to the speaker, why do visitors return to the park?", [("A", "The staff are friendly."), ("B", "The rides are exciting."), ("C", "There are always new animals.")], "A", "They hardly ever mention the rides."),
         mcq(0, "What are staff told about their uniforms?", [("A", "They will be washed at the park."), ("B", "They must be worn with trainers."), ("C", "Damaged ones are replaced free.")], "C", "Staff wash them at home, and trainers are not allowed."),
         mcq(0, "Which benefit for staff has been introduced this year?", [("A", "a longer lunch break"), ("B", "free tickets for relatives"), ("C", "cheaper goods in the shops")], "B", "Four free tickets after three months."),
         mcq(0, "What should staff do if they find a lost child?", [("A", "wait in the same place"), ("B", "take the child to the office"), ("C", "look for the parents")], "A", "Stay exactly where you are and call the control room."),
         ending(0, "Rides", DEPT, "C", "You say the same words hundreds of times a day."),
         ending(0, "Food and drink", DEPT, "A", "Some of them still meet up years later."),
         ending(0, "Gift shop", DEPT, "G", "The busiest time is the last hour of the day."),
         ending(0, "Guest services", DEPT, "B", "A half-day course on how to stay calm."),
         ending(0, "Gardens", DEPT, "E", "Work begins at six in the morning."),
         ending(0, "Entertainment", DEPT, "F", "No more than twenty minutes at a time in a costume."),
     ]},
    {"title": "Section 3: Case study on outdoor learning", "title_mn": "3-р хэсэг: Гадаа суралцах тухай судалгаа", "minutes": 7, "transcript": S3,
     "voices": {"Dr Reeve": "en-AU-Chirp3-HD-Kore", "Hannah": "en-GB-Chirp3-HD-Zephyr", "Joel": "en-GB-Chirp3-HD-Fenrir"},
     "instructions": "Questions 21-26: Choose the correct letter, A, B or C.  Questions 27-30: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "21-26: Зөв үсгийг (A, B эсвэл C) сонгоно уу.  27-30: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         mcq(0, "What surprised Hannah about the lessons in the woods?", [("A", "how noisy the children were"), ("B", "how carefully they were planned"), ("C", "how calm the teachers were")], "B", "The teachers had prepared every activity in detail. Joel was surprised by the calm."),
         mcq(0, "Why did the students not use a questionnaire?", [("A", "The children were too young to answer honestly."), ("B", "The head teacher did not allow it."), ("C", "There was not enough time.")], "A", "They would tick whatever they thought the students wanted."),
         mcq(0, "What was the students' clearest result?", [("A", "The children became fitter."), ("B", "The children were less shy in class."), ("C", "The children spoke more outdoors.")], "C", "One boy never stopped talking, and they all used longer sentences."),
         mcq(0, "What was the main difficulty for the school?", [("A", "bad weather"), ("B", "lost teaching time"), ("C", "the cost of clothes")], "B", "The journey takes an hour in all."),
         mcq(0, "Why does Dr Reeve warn them about the science marks?", [("A", "The figures may be wrong."), ("B", "The improvement was very small."), ("C", "There may be another reason for them.")], "C", "The school also had a new science teacher."),
         mcq(0, "What does Dr Reeve say about the comparison with Denmark and Norway?", [("A", "Many writers forget an important difference."), ("B", "The students should leave it out."), ("C", "It has never been made before.")], "A", "There, children are outdoors nearly every day."),
         gap(0, "The report must be cut to ______ thousand words.", ["three", "3"], "They have written four thousand."),
         gap(0, "The notes on each child should be put in a ______ at the end.", ["table"], "It will not count towards the total."),
         gap(0, "They need to add a part about ______.", ["safety"], "Every school will want to know about it."),
         gap(0, "Accidents are more common in the ______ than in the woods.", ["playground"], "There is a study on this from Scotland."),
     ]},
    {"title": "Section 4: Lecture on measuring time", "title_mn": "4-р хэсэг: Цаг хэмжих түүхийн тухай лекц", "minutes": 7, "transcript": S4,
     "voices": {"Lecturer": "en-AU-Chirp3-HD-Charon"},
     "instructions": "Questions 31-40: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "31-40: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         gap(0, "The ancient Egyptians used sundials, on which an hour was longer in ______.", ["summer"], "Hours were measured from sunrise to sunset."),
         gap(0, "In Athens, water clocks gave each ______ in court the same time.", ["speaker"], "In the law courts."),
         gap(0, "The first mechanical clocks were used mainly by ______.", ["monks"], "They had to pray at fixed times."),
         gap(0, "Early clocks had no hands, but they rang a ______.", ["bell"], "The word \"clock\" is related to words for a bell."),
         gap(0, "In 1656, Huygens built a clock with a ______.", ["pendulum"], "The error fell to about fifteen seconds a day."),
         gap(0, "John Harrison, who solved the problem of time at sea, was a ______.", ["carpenter"], "He taught himself to make clocks."),
         gap(0, "The use of one time across the country was brought about by the ______.", ["railways", "railway"], "A timetable is impossible if every station has a different time."),
         gap(0, "In some factories, workers could not bring in their own ______.", ["watch", "watches"], "They suspected that employers changed the clock."),
         gap(0, "The best modern clocks are called ______ clocks.", ["atomic"], "They would not lose a second in the age of the universe."),
         gap(0, "Phones find our position by using signals from several ______.", ["satellites"], "The time taken by each signal is measured."),
     ]},
]
