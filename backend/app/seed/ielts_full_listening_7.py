"""Full-length Listening, set 7 (original script, ~3,000 words, 40 questions).

Voices: S1 Box Office (female) + Teacher (male); S2 Presenter (female, British); S3 Mr Banerjee (male, British), Chloe (female), Dan (male);
S4 Lecturer (female, Australian)."""
from app.seed.ielts_full_reading import ending
from app.seed.ielts_tests_data import gap, mcq, multi

N = 7

S1 = """Box Office: Good morning, Lyric Theatre box office. How may I help you?
Teacher: Good morning. I'm a teacher at a secondary school, and I'd like to arrange a visit to the theatre for my literature class.
Box Office: Certainly. We offer special rates for school groups. Could I have your name, please?
Teacher: Yes, it's Rajesh Kapoor. That's K, A, P, O, O, R.
Box Office: Thank you, Mr Kapoor. And the name of your school?
Teacher: Westbrook High School. It's in the north of the city.
Box Office: Lovely. Which performance did you have in mind?
Teacher: My students are studying Romeo and Juliet this term, so I'm hoping that you have a production of it.
Box Office: We do. It's on from the third to the twenty-eighth of March. It's performed by a touring company, and the reviews have been excellent. Have you thought about a date?
Teacher: We'd prefer a weekday afternoon, if possible, since we can't go in the evening. Perhaps on the twelfth, which is a Tuesday?
Box Office: The twelfth is a matinee, starting at two o'clock, but I'm afraid we have another school group that day, and there are only twenty seats left. How many students are you bringing?
Teacher: There'll be thirty-five students, plus three teachers.
Box Office: Then the twelfth won't be big enough. The next matinee is on Thursday the fourteenth, and we have plenty of seats then. The performance starts at two o'clock, and it lasts two and a half hours, including a twenty-minute interval.
Teacher: The fourteenth is fine. It would mean that we leave the school at one, which is no problem.
Box Office: Then I'll put you down for the fourteenth. So that's thirty-five students and three teachers. The price for school groups is twelve pounds per student, and the teachers go free, if you have one for every ten students.
Teacher: That works out well. So it's four hundred and twenty pounds in total. Is there any additional discount for state schools?
Box Office: Yes, if you're from a state school, you can have a further ten per cent off. I'll apply that to your booking.
Teacher: That's marvellous. Thank you.
Box Office: Now, you'll need to pay a deposit to confirm the booking. It's twenty-five per cent of the total, and it's refundable up to four weeks before the performance. The balance is due two weeks before.
Teacher: I understand. Can the school pay by invoice? Our finance office doesn't usually use cards.
Box Office: Yes, we can send an invoice, but we need an official purchase order number from the school.
Teacher: I'll get that from the finance office this afternoon. Do you need it today?
Box Office: By the end of the week would be fine. If we haven't received it, we'll have to release the seats.
Teacher: Understood. Now, I wanted to ask about access. One of my students uses a wheelchair.
Box Office: That's no problem at all. We have four wheelchair spaces in the stalls, and a companion can sit beside the student. There's a lift from the foyer, and the toilets are accessible. Please let us know in advance, so that we can reserve the space.
Teacher: I'll tell you the student's name later. Are there any other educational resources? I'd like to prepare my students beforehand.
Box Office: Yes, we produce a free study pack for each of our productions. It includes a summary of the plot, background information about the director's approach, and some activities to do in class. We can email it to you.
Teacher: That would be very useful. Also, is it possible for students to meet the actors after the show?
Box Office: The company offers a question-and-answer session, in the theatre, for about twenty minutes after each matinee. You don't need to book it, but I'd advise you to let the actors know in advance, so I'll make a note on the booking.
Teacher: Excellent. Where should we meet when we arrive?
Box Office: Your group should arrive by half past one, and you can wait in the foyer. A member of staff will be there to show you to your seats. There's also a cloakroom, where you can leave coats and bags. It's free for groups.
Teacher: That's all very clear. Thank you. What's your email address, so that I can send the purchase order?
Box Office: It's groups at lyrictheatre dot org. That's groups, with an s, at lyrictheatre, all one word, dot org.
Teacher: Thank you very much. You've been extremely helpful.
Box Office: It's a pleasure, Mr Kapoor. We look forward to welcoming you."""

S2 = """Hello, and welcome to Travel Talk. I'm Sophie Grant, and today I'd like to tell you about a destination that has become one of the most popular holiday choices for people who like both beaches and adventure: the islands of the Aegean Sea. I've just come back from a three-week trip, so I can give you plenty of practical advice. I've divided the talk into three parts: first, how to get around; second, where to stay; and third, my recommendations for four of the islands.

Let me begin with getting around. The islands are connected by ferries, and the timetable depends very much on the season. In summer, there are frequent services, but in winter some routes are reduced to one or two a week, and in bad weather they can be cancelled altogether. The cheapest option is the slow ferry, which is rather uncomfortable but gives you a wonderful view of the sea. The fast catamarans are about twice as expensive, but they take half the time. My advice is to book your tickets online in advance, particularly in July and August, but not before you have decided on your route, as changes are often expensive.

On the larger islands, public buses are reliable and cheap, but they don't go to all of the smaller villages. Many visitors rent a scooter, which costs about twenty euros a day. I'd urge caution here, because the roads are narrow and steep, and every year several tourists are injured. If you have not ridden one before, I would suggest that you choose a small car instead, or an electric bicycle.

On to accommodation. Hotels are plentiful, but I found that small family-run guesthouses were much better value, and the owners often give you advice about hidden beaches and local restaurants that you won't find in a guide. Prices are lowest in May and September, which, in my opinion, are the best months to go, since the weather is warm but the crowds are gone. July and August can be extremely hot, with temperatures above thirty-five degrees, and the beaches are very crowded.

Now, the four islands. The first is Santorini, which is probably the most famous of them all. It's the remains of an enormous volcano that erupted about three and a half thousand years ago, and the white villages perched along the cliffs are spectacular, especially at sunset. But it's also the most expensive island, and the main village is packed with tourists. If you want to see it without the crowds, go in the early morning.

The second is Naxos, which is the largest of the islands in the central group. It has long sandy beaches, mountain villages, and a number of ancient temples. It's particularly good for families, because the water is shallow and the beaches slope gently. The local cheese and potatoes are excellent, and the prices in the restaurants are far lower than on Santorini. For me, this was the best island of the trip.

The third is Milos, which has a very different character. It's a volcanic island, like Santorini, but it's famous for its extraordinary rock formations, and its colourful fishing villages. The best way to see the coast is to take a boat trip around the island, which takes a full day and includes stops for swimming in sea caves. It's quieter than the others, and it attracts people who like walking and photography.

And the fourth is Amorgos, which is the most remote. It is reached only by slow ferry, and the journey from Naxos takes about three hours. There's one famous monastery, built into the side of a cliff, which you reach by climbing a steep path of about forty minutes. There's no airport and no large hotels, and that's exactly why people love it. If you want a real escape, it's the place to go. But take cash with you, because there are only two cash machines on the island, and they're often empty.

A few final tips. Always carry a hat and sunscreen, because the sun is stronger than you think. Learn a few words of Greek, since people appreciate the effort, and almost everybody responds with a smile. And be prepared for your plans to change. Ferries run late, and the best experiences are often the ones that nobody planned.

That's all for today. Next week, I'll be talking to a travel writer about the best train journeys in Europe. Until then, happy travels."""

S3 = """Mr Banerjee: Chloe, Dan, thanks for coming. I wanted to discuss the film studies assignment with you. You're making a short documentary about the closure of the old cinema in the town, aren't you?
Chloe: That's right. It was on the high street for ninety years, and it closed last summer. We thought it would be interesting to find out what happened and how local people feel about it.
Dan: We've done most of the filming, but now we're beginning to edit it, and we're having a few problems.
Mr Banerjee: Let's hear them. How much footage do you have?
Dan: About six hours, which has to be cut down to ten minutes.
Mr Banerjee: That's a normal ratio for a documentary, if not a low one. Don't be discouraged. What are you finding hardest?
Chloe: The interviews. We spoke to eight people, including the last manager, but the sound quality is very uneven. In some of the clips, you can hear traffic.
Mr Banerjee: That's a frequent problem when you film outdoors. If you can't re-record, I'd suggest using subtitles for the quietest parts, and adding some background music at a low level to cover the noise. But be careful not to let the music dominate.
Dan: We could use some of the old photographs as well. The manager lent us a box of pictures from the nineteen fifties.
Mr Banerjee: Excellent. Archive material gives a documentary depth. Make sure you ask permission, and that you give credit to the owner at the end. Now, what about the structure? Have you decided on how it will begin?
Chloe: I'd like to start with a shot of the empty building, with the sound of an old film projector playing, and then move to the interviews.
Dan: I'm not so sure. I think it would be better to start with the manager, speaking about his first day at work, because it's more personal and it immediately draws the viewer in.
Mr Banerjee: Both are possible. My advice would be to start with the image, because it's stronger visually, and then cut quickly to the manager's voice. That way you get the benefit of both.
Chloe: That's a good compromise. Dan?
Dan: Yes, I can accept that.
Mr Banerjee: Now, the argument of the film. At the moment, it seems to say that the closure was a tragedy, caused by the multiplex outside the town. Is that a fair picture?
Chloe: That's what most of the people told us. But the manager mentioned that the building needed expensive repairs, which the owners couldn't afford.
Mr Banerjee: Then you ought to include that. A good documentary presents more than one perspective, even if you have a point of view of your own. You could ask someone from the council, or a film historian, to give another viewpoint.
Dan: We did email the council, but they haven't replied.
Mr Banerjee: Try telephoning instead. People often respond to a call when they ignore emails. If it doesn't work, you can say in the film that the council was contacted and declined to comment, which is often interesting in itself.
Chloe: That's a good idea. We'll phone them tomorrow.
Mr Banerjee: One more issue is the length of your shots. Looking at your rough cut, some of them are very long, and the film feels slow. Try to vary the rhythm, with short clips alternating with longer ones.
Dan: Okay. And is it all right if we use a free editing program? The college software is always busy.
Mr Banerjee: That's fine, provided you can export the final film in the right format. I'll send you a list of the technical requirements. Remember that the deadline is the twenty-second of November, and I'll need to see a rough version a week before.
Chloe: We'll make sure of that. Thank you very much, Mr Banerjee.
Dan: Yes, that was really helpful. See you next week."""

S4 = """Good morning. This is the first lecture in our series on the history of languages, and I'd like to begin with a question that most of you have probably never asked: how did English become the most widely used language in the world? It's a surprising story, because for much of its history English was a small and rather unimportant language, spoken in one corner of Europe.

The story begins in the fifth century, when groups of settlers from what is now northern Germany and Denmark, the Angles, the Saxons and the Jutes, crossed the North Sea and settled in Britain. The people already living there spoke Celtic languages, and they were pushed westwards, into Wales, Cornwall and Scotland. The language of the newcomers is known as Old English, and if you heard it today, you wouldn't understand a word. It had a complicated grammar, with different endings for nouns, a bit like modern German, and a vocabulary that was almost entirely Germanic. The oldest long poem in the language, Beowulf, was probably written down around the year one thousand, although the story is much older.

The first big change came from the Vikings, who raided and then settled in the north and east of England from the eighth century onwards. Their language, Old Norse, was similar enough to Old English that speakers could understand each other, and the two languages mixed. We can still see the effects today. Words like sky, egg, window and the pronouns they, them and their come from Norse. Some linguists believe that the simplification of English grammar began at this time, because people from the two groups were trying to communicate with one another and dropped many of the difficult word endings.

The second and greater change was the Norman Conquest in ten sixty-six. William of Normandy defeated the English king, and for about three hundred years the ruling class of England spoke French. English survived as the language of ordinary people, but the vocabulary was transformed. Thousands of French words entered the language, and they usually belonged to the areas of government, law, fashion and food. A nice example is the words for animals and meat. The farmers, who were English, kept cows, sheep and pigs, but the nobles, who were French, ate beef, mutton and pork. The words reflect the two social classes. By the time English returned as the official language in the fourteenth century, it had changed so much that we call it Middle English. Chaucer, who wrote The Canterbury Tales in the late fourteenth century, is the best-known author of this period, and with a little effort, a modern reader can follow his poetry.

The next development was the printing press. William Caxton set up the first English press in fourteen seventy-six, and printed books helped to standardise spelling, because printers needed to decide on a single form for each word. Unfortunately, this happened just when pronunciation was changing. During the fifteenth and sixteenth centuries, the vowels of English underwent what is known as the Great Vowel Shift: long vowels moved to a higher position in the mouth. But the spelling stayed more or less fixed, which explains why English spelling is so irregular and why we write 'knight' with letters that haven't been pronounced for centuries.

By the time of Shakespeare, at the end of the sixteenth century, English had developed into the form that we call Early Modern English. Shakespeare himself is credited with introducing about seventeen hundred new words, although some scholars believe that this figure is exaggerated. He and his contemporaries were also able to borrow freely from Latin and Greek, as the Renaissance spread new ideas.

The global spread of English, however, began with the growth of the British Empire. English was carried to North America, Australia, India and parts of Africa, and in the twentieth century, the economic and cultural power of the United States made it the dominant language of business, science and popular culture. Today, there are about 400 million native speakers, but more than a billion people use it as a second or foreign language. In other words, non-native speakers now outnumber native speakers by a large margin, and this has led some linguists to argue that English no longer belongs to any single country.

What does the future hold? Many experts predict that English will continue to split into regional varieties, in the same way as Latin did, and that these will gradually become different languages. Others believe that the Internet and global media will keep them together. It is impossible to be certain. What we can say with confidence is that a language is never finished; it is always changing, and each generation speaks a little differently from the one before.

For our next session, we'll turn to the history of writing systems. Please read the introduction to the course reader."""

ISL = [("A", "has the highest prices"), ("B", "is best for families"), ("C", "is the most remote"), ("D", "is known for sea caves"), ("E", "has no beaches"), ("F", "has the largest airport")]
OPT5 = lambda *t: list(zip("ABCDE", t))

PARTS = [
    {"title": "Section 1: School theatre visit", "title_mn": "1-р хэсэг: Сургуулийн театрт зочлох захиалга", "minutes": 8, "transcript": S1,
     "voices": {"Box Office": "en-GB-Chirp3-HD-Kore", "Teacher": "en-GB-Chirp3-HD-Orus"},
     "instructions": "Questions 1-10: Complete the booking form. Write ONE WORD AND/OR A NUMBER for each answer.",
     "instructions_mn": "1-10: Захиалгын маягтыг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ба/эсвэл ТОО бичнэ.",
     "questions": [
         gap(0, "Surname: ______", ["kapoor"], "Spelled out."),
         gap(0, "School: ______ High School", ["westbrook"], "In the north of the city."),
         gap(0, "Play: Romeo and ______", ["juliet"], "Studied this term."),
         gap(0, "Date of performance: ______ March", ["14", "14th", "fourteenth", "fourteen"], "The twelfth is too full."),
         gap(0, "Start time: ______ p.m.", ["2", "two", "2.00", "2pm"], "A matinee."),
         gap(0, "Number of students: ______", ["35", "thirty-five", "thirty five"], "Plus three teachers."),
         gap(0, "Price per student: £______", ["12", "twelve"], "Teachers go free."),
         gap(0, "Further discount of ______ per cent for state schools", ["10", "ten"], "Applied to the booking."),
         gap(0, "Deposit: ______ per cent of the total", ["25", "twenty-five", "twenty five"], "Refundable up to four weeks before."),
         gap(0, "The school needs to send an official purchase ______ number", ["order"], "By the end of the week."),
     ]},
    {"title": "Section 2: Radio talk on the Aegean islands", "title_mn": "2-р хэсэг: Эгейн тэнгисийн арлуудын тухай радио яриа", "minutes": 8, "transcript": S2,
     "voices": {"Presenter": "en-GB-Chirp3-HD-Leda"},
     "instructions": "Questions 11-15: Choose the correct letter, A, B or C.  Questions 16-19: Which island has each feature? Choose the correct letter, A-F.  Question 20: Complete the sentence. Write ONE WORD ONLY.",
     "instructions_mn": "11-15: Зөв үсгийг сонгоно уу.  16-19: Арал бүрийн онцлог аль нь вэ? Зөв үсгийг (A-F) сонгоно уу.  20: Өгүүлбэрийг бөглөнө үү. НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         mcq(0, "What does the speaker say about winter ferries?", [("A", "They run more often."), ("B", "Some are reduced to one or two a week."), ("C", "They are cheaper.")], "B", "Some can be cancelled in bad weather."),
         mcq(0, "The fast catamarans are", [("A", "slower and cheaper"), ("B", "twice as expensive and half the time"), ("C", "the same price as the slow ferry")], "B", "Twice the price, half the time."),
         mcq(0, "What does the speaker recommend to a first-time scooter rider?", [("A", "a scooter"), ("B", "a bus pass"), ("C", "a small car or an electric bicycle")], "C", "Roads are narrow and steep."),
         mcq(0, "The speaker thinks the best months to travel are", [("A", "May and September"), ("B", "July and August"), ("C", "December and January")], "A", "Warm but quiet."),
         mcq(0, "Guesthouses are better value because", [("A", "they are on the beach"), ("B", "the owners give local advice"), ("C", "breakfast is included")], "B", "Hidden beaches and restaurants."),
         ending(0, "Santorini", ISL, "A", "The most expensive island."),
         ending(0, "Naxos", ISL, "B", "Shallow water and gently sloping beaches."),
         ending(0, "Milos", ISL, "D", "Boat trips include sea caves."),
         ending(0, "Amorgos", ISL, "C", "Reached only by slow ferry; no airport."),
         gap(0, "On Amorgos, there are only two cash ______, which are often empty.", ["machines"], "Take cash with you."),
     ]},
    {"title": "Section 3: Documentary tutorial", "title_mn": "3-р хэсэг: Баримтат киноны зөвлөгөө", "minutes": 7, "transcript": S3,
     "voices": {"Mr Banerjee": "en-GB-Chirp3-HD-Puck", "Chloe": "en-GB-Chirp3-HD-Aoede", "Dan": "en-GB-Chirp3-HD-Fenrir"},
     "instructions": "Questions 21-22: Choose TWO letters, A-E.  Questions 23-25: Choose the correct letter, A, B or C.  Questions 26-30: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "21-22: Хоёр үсгийг сонгоно уу.  23-25: Зөв үсгийг сонгоно уу.  26-30: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         *multi(0, "n13", "Which TWO problems with the interviews are mentioned?",
                OPT5("The sound quality is uneven.", "Some people refused to speak.", "Traffic can be heard in some clips.", "The lighting was poor.", "The recordings were lost."), "AC",
                "Uneven sound; traffic noise."),
         mcq(0, "Mr Banerjee suggests that the film should begin with", [("A", "the manager's story only"), ("B", "an image of the building and then the manager's voice"), ("C", "a map of the town")], "B", "Compromise."),
         mcq(0, "What does Mr Banerjee say about the argument of the film?", [("A", "It should include more than one perspective."), ("B", "It should only show local opinion."), ("C", "It should avoid the repair costs.")], "A", "Include the building's repair costs and another viewpoint."),
         mcq(0, "If the council does not respond, the students should", [("A", "leave it out"), ("B", "say that it declined to comment"), ("C", "invent a reply")], "B", "Often interesting in itself."),
         gap(0, "The old photographs date from the nineteen ______.", ["fifties", "1950s", "50s"], "Lent by the manager."),
         gap(0, "The students must give ______ to the owner of the photographs at the end.", ["credit"], "Ask permission too."),
         gap(0, "Some shots are very ______, so the film feels slow.", ["long"], "Vary the rhythm."),
         gap(0, "The students may use a free ______ program.", ["editing"], "If the format is right."),
         gap(0, "A rough version must be shown a ______ before the deadline.", ["week"], "Deadline is 22 November."),
     ]},
    {"title": "Section 4: Lecture on the history of English", "title_mn": "4-р хэсэг: Англи хэлний түүхийн тухай лекц", "minutes": 7, "transcript": S4,
     "voices": {"Lecturer": "en-AU-Chirp3-HD-Aoede"},
     "instructions": "Questions 31-40: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "31-40: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         gap(0, "English began when the Angles, Saxons and Jutes crossed the ______ Sea.", ["north"], "Fifth century."),
         gap(0, "The oldest long poem in the language is ______.", ["beowulf"], "Written down around 1000."),
         gap(0, "The Viking language was called Old ______.", ["norse"], "Gave us sky, egg, window."),
         gap(0, "The Norman Conquest took place in ______.", ["1066", "ten sixty-six", "ten sixty six"], "William of Normandy."),
         gap(0, "The nobles ate beef, mutton and ______.", ["pork"], "French words for meat."),
         gap(0, "Chaucer wrote The Canterbury ______.", ["tales"], "Middle English."),
         gap(0, "William Caxton set up the first English printing ______.", ["press"], "In 1476."),
         gap(0, "The Great Vowel ______ changed pronunciation, but spelling stayed fixed.", ["shift"], "Fifteenth and sixteenth centuries."),
         gap(0, "More than a ______ people use English as a second or foreign language.", ["billion"], "Non-native speakers outnumber natives."),
         gap(0, "Some experts think English will split into regional ______, like Latin did.", ["varieties", "languages"], "Or the Internet may keep it together."),
     ]},
]
