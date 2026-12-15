"""Full-length Listening, set 8 (original script, ~3,000 words, 40 questions).

Voices: S1 Registrar (female) + Student (male); S2 Ranger (male, Australian); S3 Dr Vance (female, British), Kai (male), Nora (female);
S4 Lecturer (male, British)."""
from app.seed.ielts_full_reading import ending
from app.seed.ielts_tests_data import gap, mcq, multi

N = 8

S1 = """Registrar: Good morning, Oakland Language School. This is Emma speaking.
Student: Good morning. My name is Kenji Watanabe, and I'm calling from Japan. I'd like to join an English course at your school this summer.
Registrar: Hello, Kenji, thank you for calling. I'll be glad to help. Could you spell your family name for me?
Student: Yes, it's W, A, T, A, N, A, B, E.
Registrar: Thank you. And I understand you're calling from Osaka?
Student: That's right. I'm twenty-three, and I work for an engineering company. My company will pay for the course, because I need English for meetings with our overseas partners.
Registrar: That's very common among our students. Have you studied English before?
Student: For six years at school, and then evening classes. I took an online test, and my result was intermediate, which they said was level B1.
Registrar: Good. We'll test you again on your first day, to be sure that you're in the right class. We have several kinds of course. The general English course has twenty lessons a week, and the intensive course has thirty. There's also a business English course, which is held in the afternoons.
Student: I think the business course would be the best for me, because that's what I'll use English for.
Registrar: That's a sensible choice. However, the business course only starts at upper-intermediate level, which is B2, so with a B1 result you'd have to start with general English first. How long are you able to stay?
Student: Six weeks, from the fourth of July to the thirteenth of August.
Registrar: Then I'd suggest the general course for the first three weeks, and then, if you make progress, you could move to business English for the second half. Many students do just that.
Student: That sounds ideal. What are the class times?
Registrar: The general course runs in the mornings, from nine until half past twelve, Monday to Friday. In the afternoon, there are optional activities, such as conversation clubs, and trips.
Student: How much is the course, and what does that include?
Registrar: General English costs two hundred and forty pounds a week. The fee includes your textbooks, which you can keep, and access to the self-study centre. The business course is three hundred pounds a week, but there's a discount if you stay more than four weeks.
Student: I see. And accommodation? Is that included?
Registrar: No, but we can organise it for you. Most students choose a homestay, where you live with a local family and have breakfast and dinner. That's one hundred and sixty-five pounds a week. The other option is the student residence, which is cheaper, at one hundred and ten pounds a week, but there are no meals.
Student: I'd like a homestay, because I'd like to practise English at home too. Is it possible to request a family with no pets? I'm allergic to cats.
Registrar: Of course, I'll note that on your form. Would you like a family with children, or without?
Student: Without, if possible, since I'll be studying in the evenings.
Registrar: That's no problem. Now, how will you travel from the airport? We offer a pick-up service, which costs forty-five pounds each way. A driver will meet you at the arrivals hall with your name on a card.
Student: That would be a great help. My flight arrives at Heathrow at half past six in the morning on the third of July, so I'll be a day early.
Registrar: Then the family will expect you on the third, and the first night will be included in the accommodation price. We'll arrange the pick-up for that time.
Student: Thank you. And what do I need to do to book?
Registrar: You'll need to fill in an application form, which I'll email to you, and pay a deposit of one hundred pounds. The rest must be paid at least four weeks before you start.
Student: Can I pay by credit card?
Registrar: Yes, or by bank transfer. We'll send you the details. Also, you'll need to arrange your own travel insurance. It's a requirement of the school.
Student: That's fine. What's your email address, so that I can send you my passport details?
Registrar: It's admissions at oaklandschool dot co dot uk. That's A, D, M, I, S, S, I, O, N, S, at oaklandschool.
Student: Thank you very much. I'm looking forward to it.
Registrar: So are we, Kenji. We'll be in touch very soon. Goodbye."""

S2 = """Good morning, everyone, and welcome to Redwood National Park. My name's Ben Carter, and I've been a ranger here for eleven years. I'd like to spend about ten minutes telling you about the park, the main trails and some of the rules, and then you'll be free to set off. If you have your trail maps, please keep them handy.

First, some background. The park was created in nineteen sixty-eight to protect the last remaining areas of old-growth redwood forest in the region. Redwoods are the tallest trees on Earth. The highest one in the park is about a hundred and fifteen metres, and it's more than seven hundred years old. Some of the oldest trees were already alive when the Romans left Britain. Before the park was created, more than ninety per cent of the original forest had been cut down for timber, and it was only the efforts of conservation groups that saved the rest.

Today the park receives about half a million visitors a year, and most come between June and September. If you can, visit in the spring or autumn, as the forest is quieter, and you'll have a better chance of seeing wildlife. The most common animals are deer, which you'll see everywhere, and black bears, although they're shy, and you'd be lucky to see one. We also have a small population of elk, and, in the rivers, salmon, which return to spawn in the autumn.

Let me now describe the four main trails. The first is the Cathedral Trail, which is an easy loop of two kilometres. It's flat and paved, and suitable for wheelchairs and pushchairs. It goes through the heart of the old forest, where the trees are so tall that very little light reaches the ground. It takes about forty minutes, and it's the best choice if you have young children or elderly relatives.

The second is the River Trail, which is about eight kilometres long, and follows the river through the valley. It's mostly level, but there are a few muddy sections, so you'll need proper footwear. It's a popular route for people who like fishing and bird watching, and in the autumn, you can watch the salmon swimming upstream. Allow about three hours.

The third is the Summit Trail. It's the most demanding in the park, and it's a steep climb of eleven kilometres, with a height gain of about eight hundred metres. The reward is a spectacular view over the whole forest and, on a clear day, the ocean. You should allow five or six hours, and bring plenty of water, a hat, and warm clothes, as the weather at the top can change suddenly. Please start before noon, because it gets dark early in the forest, and we do not want to have to search for anyone after dark.

The fourth is the Coast Trail, which runs along the cliffs for about six kilometres. It's not strictly part of the forest, but it's one of the most beautiful walks in the park. In winter and spring, you can see grey whales migrating, and sea lions rest on the rocks below. It is quite exposed, so be careful on windy days, and keep well away from the edge.

Now for the rules. First, please stay on the marked paths. The roots of the redwoods are shallow, and when many people walk around the trees, the soil is compressed, and the trees can be damaged. Second, there is no camping except in the three official campsites, which should be booked in advance on the park's website. Third, fires are prohibited at all times, even in the dry months, when the risk is extremely high. Fourth, please take your rubbish home with you, as there are no bins on the trails. And finally, if you do meet a bear, don't run. Stay calm, speak firmly, make yourself look big, and move away slowly. It's rare to have any problem, but it's better to be prepared.

A few practical points. The visitor centre, where you can get food and drinks, is open from nine until five. There's no mobile phone signal in most of the park, so tell somebody where you are going, and when you expect to return. In an emergency, you can use the yellow telephones, which are located at each trailhead. And if you're interested, there's a guided walk with a ranger every afternoon at two o'clock, which lasts one hour and costs nothing. It starts from the visitor centre, and I'll be leading it today.

Does anyone have any questions? No? Then enjoy your day, and I hope you see something that you'll remember for the rest of your lives."""

S3 = """Dr Vance: Good afternoon, Kai, Nora. I've been looking forward to this meeting, as I know you've chosen a challenging topic for the seminar presentation: the ethics of using artificial intelligence in recruitment.
Nora: Yes, we thought that it would be topical, as more and more companies use software to screen job applicants.
Kai: But we've found it difficult to decide what our own position should be. There are strong arguments on both sides.
Dr Vance: That's a good starting point for an ethics seminar. Tell me about the arguments in favour.
Nora: The main one is efficiency. A large company can receive thousands of applications for a single job, and software can read them in a few minutes. It also saves money.
Kai: And some people claim that it's fairer than a human decision, because a computer doesn't get tired, or have a bad day, or prefer candidates who remind it of itself.
Dr Vance: That second argument is contentious. Can you explain why?
Kai: Because the software learns from past data. If a company has mainly hired men in the past, the system may learn that men are better candidates, and reject women, even though no one intended that.
Dr Vance: Exactly. This is known as algorithmic bias, and there are real cases of it. One large company had to abandon its recruiting tool for this reason. Do you have any more examples?
Nora: We found a study of video interviews, where software analyses the candidate's facial expressions and tone of voice. Critics say there's no evidence that these things predict job performance, and that it could discriminate against people with disabilities, or people from other cultures.
Dr Vance: Good. Now, how are you going to structure your presentation? You only have twenty minutes.
Kai: I thought we could begin with a short case study, then present the arguments for and against, and end with a discussion, in which we ask the class to vote.
Nora: I'd like to add a section on regulation. In some countries, there are already laws which require companies to tell applicants when software is used.
Dr Vance: That's a worthwhile addition, but with twenty minutes, you'll need to be selective. I'd advise you to reduce the arguments to three on each side. It's better to treat a few points in depth.
Kai: That's sensible. Should we use slides?
Dr Vance: Yes, but keep them simple. A common mistake is to put whole paragraphs on a slide, and then to read them aloud. Use a few key words and an image, and speak naturally.
Nora: What about the discussion? Last time, our group asked a question and nobody replied.
Dr Vance: That happens. One way to avoid it is to give the audience a task. For example, ask them to work in pairs for two minutes, and decide whether they'd be happy to be interviewed by a computer. Then you ask a few pairs to report back.
Kai: That's a good idea. And how should we do the references? Do we need them on the slides?
Dr Vance: Put short references on the slides, with the author and year, and give a complete list on the final slide. And please send me a copy of the full list in advance, in case any of your sources need checking.
Nora: When should we send you the slides?
Dr Vance: By Thursday, if possible. That gives me time to read them, and we could meet on Friday for a rehearsal.
Kai: Thank you. Could we do the rehearsal in the room where the seminar will take place?
Dr Vance: Yes, I'll book Room 14 for Friday at ten. Test the projector and the microphone, since technical problems are the main cause of stress.
Nora: Thank you, Dr Vance. We feel more confident now.
Dr Vance: You're welcome. I'm sure you'll do well."""

S4 = """Good afternoon. In today's lecture, I'd like to look at the history of the Olympic Games, from their origins in ancient Greece to the global event that we know today. As we go along, I want you to think about a question: has the spirit of the Games changed, or are we simply looking back at the past through rose-tinted glasses?

The ancient Games began in the year seven seventy-six BC, at Olympia, in southern Greece, according to the earliest records. They were held every four years, in honour of the god Zeus, and for several centuries they were part of a religious festival. At first there was only one event, a short running race of about two hundred metres, known as the stadion. Over time more events were added: longer races, wrestling, boxing, chariot racing, and the pentathlon, which combined five different sports.

A few features of the ancient Games might surprise you. All the competitors were men, and they competed naked, which the Greeks regarded as a tribute to the human body. Married women were not allowed to watch, though unmarried girls could. A truce was declared before each Games, so that athletes and spectators could travel safely, even if their cities were at war. And the prize was just a wreath of olive leaves, though winners were treated as heroes in their home cities, and sometimes received free meals for life.

The ancient Games lasted for nearly twelve hundred years, until about three hundred and ninety-three AD, when the Roman emperor Theodosius banned them as a pagan festival. For fifteen centuries, nothing like them took place.

The modern Games owe their existence largely to one man, a French aristocrat named Pierre de Coubertin. He was convinced that sport could improve both education and relations between nations, and he campaigned for years to revive the Games. In eighteen ninety-four, he persuaded delegates from several countries to establish the International Olympic Committee, and two years later, in eighteen ninety-six, the first modern Olympics were held in Athens. There were only about two hundred and forty athletes, all men, from fourteen countries, and the largest group was the Greeks, who were the hosts.

The early Games were rather chaotic. The Paris Games in nineteen hundred and the St Louis Games in nineteen oh four were held as part of world fairs, and they lasted for several months. In nineteen oh four, the marathon was won by a runner who had travelled part of the course in a car, though he was disqualified after being found out. Women were allowed to compete for the first time in nineteen hundred, in golf and tennis, but progress was slow. It was not until the London Games of two thousand and twelve that every participating country sent at least one woman.

The Games have never been free of politics. They were cancelled three times, in nineteen sixteen, nineteen forty and nineteen forty-four, because of the world wars. In nineteen thirty-six, the Berlin Games were used by the German government as propaganda, though the black American athlete Jesse Owens won four gold medals, which undermined the Nazi claim to racial superiority. In nineteen eighty and nineteen eighty-four, the Games were boycotted, first by the United States and its allies, and then by the Soviet Union and its allies.

Another issue is cost. Hosting the Games requires enormous investment in stadiums, transport and security, and many host cities have been left with huge debts and unused buildings. The Montreal Games of nineteen seventy-six took thirty years to pay off. As a result, fewer cities are now willing to bid, and the Olympic committee has begun to encourage the use of existing venues.

Doping is a further problem. Athletes have been tempted to use banned substances ever since the early twentieth century, and the testing system, which was introduced in nineteen sixty-eight, has always been one step behind the cheats. In recent years, entire national teams have been punished for organised cheating.

And yet the Games continue to inspire. Today, more than two hundred countries take part, and over three billion people watch the Games on television or online. The Paralympic Games, which began in nineteen forty-eight as a small sports day for injured soldiers, have grown into one of the biggest sporting events in the world.

To return to my question: I think the answer is a bit of both. The ideals of fair play and friendship remain, but the Games have always been shaped by the societies in which they are held. In next week's lecture, we will look at the economics of hosting. Please read the case study on Montreal beforehand."""

TRAIL = [("A", "is suitable for wheelchairs"), ("B", "is good for watching fish"), ("C", "offers a view of the ocean"), ("D", "is where whales can be seen"), ("E", "needs a booking"), ("F", "is closed in winter")]
OPT5 = lambda *t: list(zip("ABCDE", t))

PARTS = [
    {"title": "Section 1: Language school enquiry", "title_mn": "1-р хэсэг: Хэлний сургуулийн лавлагаа", "minutes": 8, "transcript": S1,
     "voices": {"Registrar": "en-GB-Chirp3-HD-Aoede", "Student": "en-GB-Chirp3-HD-Charon"},
     "instructions": "Questions 1-10: Complete the application form. Write ONE WORD AND/OR A NUMBER for each answer.",
     "instructions_mn": "1-10: Өргөдлийн маягтыг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ба/эсвэл ТОО бичнэ.",
     "questions": [
         gap(0, "Surname: ______", ["watanabe"], "Spelled out."),
         gap(0, "Lives in: ______ (Japan)", ["osaka"], "Calling from Osaka."),
         gap(0, "Reason for study: meetings with overseas ______", ["partners"], "His company is paying."),
         gap(0, "Current level: ______ (B1)", ["intermediate"], "From an online test."),
         gap(0, "Course for the first three weeks: ______ English", ["general"], "Business course needs B2."),
         gap(0, "Course fee: £______ a week", ["240", "two hundred and forty"], "Textbooks included."),
         gap(0, "Accommodation: ______ with breakfast and dinner", ["homestay", "home stay"], "£165 a week."),
         gap(0, "Allergic to ______", ["cats", "cat"], "A family with no pets."),
         gap(0, "Airport pick-up costs £______ each way", ["45", "forty-five", "forty five"], "Heathrow."),
         gap(0, "Deposit: £______", ["100", "one hundred", "a hundred"], "The rest four weeks before."),
     ]},
    {"title": "Section 2: National park talk", "title_mn": "2-р хэсэг: Үндэсний цэцэрлэгт хүрээлэнгийн яриа", "minutes": 8, "transcript": S2,
     "voices": {"Ranger": "en-AU-Chirp3-HD-Orus"},
     "instructions": "Questions 11-12: Choose TWO letters, A-E.  Questions 13-16: Choose the correct letter, A, B or C.  Questions 17-20: Which trail has each feature? Choose the correct letter, A-F.",
     "instructions_mn": "11-12: Хоёр үсгийг сонгоно уу.  13-16: Зөв үсгийг сонгоно уу.  17-20: Мөрийн онцлог аль нь вэ? Зөв үсгийг (A-F) сонгоно уу.",
     "questions": [
         *multi(0, "n14", "Which TWO animals are mentioned as common in the park?",
                OPT5("deer", "wolves", "black bears", "tigers", "kangaroos"), "AC", "Deer everywhere; black bears are shy."),
         mcq(0, "When was the park created?", [("A", "1948"), ("B", "1968"), ("C", "1996")], "B", "To protect old-growth forest."),
         mcq(0, "How much of the original forest was cut down before the park was created?", [("A", "over 90 per cent"), ("B", "about 50 per cent"), ("C", "under 10 per cent")], "A", "For timber."),
         mcq(0, "The best time to visit for fewer people is", [("A", "summer"), ("B", "spring or autumn"), ("C", "winter only")], "B", "Quieter, and more wildlife."),
         mcq(0, "Hikers on the Summit Trail should start before", [("A", "noon"), ("B", "two o'clock"), ("C", "dark")], "A", "It gets dark early in the forest."),
         ending(0, "Cathedral Trail", TRAIL, "A", "Flat and paved."),
         ending(0, "River Trail", TRAIL, "B", "Salmon swimming upstream."),
         ending(0, "Summit Trail", TRAIL, "C", "Views of the forest and the ocean."),
         ending(0, "Coast Trail", TRAIL, "D", "Grey whales migrating."),
     ]},
    {"title": "Section 3: Seminar preparation", "title_mn": "3-р хэсэг: Семинарын бэлтгэл", "minutes": 7, "transcript": S3,
     "voices": {"Dr Vance": "en-GB-Chirp3-HD-Leda", "Kai": "en-GB-Chirp3-HD-Puck", "Nora": "en-GB-Chirp3-HD-Zephyr"},
     "instructions": "Questions 21-22 and 23-24: Choose TWO letters, A-E for each pair.  Questions 25-27: Choose the correct letter, A, B or C.  Questions 28-30: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "21-24: Хос тус бүрээс хоёр үсгийг сонгоно уу.  25-27: Зөв үсгийг сонгоно уу.  28-30: Тэмдэглэлийг бөглөнө үү. НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         *multi(0, "n15", "Which TWO arguments in favour of recruitment software do the students mention?",
                OPT5("It is efficient.", "It is always accurate.", "It saves money.", "It is liked by candidates.", "It reduces the number of jobs."), "AC",
                "Efficiency and cost."),
         *multi(0, "n16", "Which TWO criticisms of video interview software are mentioned?",
                OPT5("There is no evidence it predicts performance.", "It is too slow.", "It could discriminate against some people.", "It is too expensive.", "It needs special cameras."), "AC",
                "Facial expressions and tone of voice."),
         mcq(0, "What happens when software learns from past hiring data?", [("A", "It may repeat past bias."), ("B", "It always improves fairness."), ("C", "It ignores gender.")], "A", "Algorithmic bias."),
         mcq(0, "Dr Vance advises the students to include", [("A", "six arguments on each side"), ("B", "three arguments on each side"), ("C", "no arguments, only a case study")], "B", "Twenty minutes only."),
         mcq(0, "To get the audience to take part, Dr Vance suggests", [("A", "a vote"), ("B", "a written test"), ("C", "a two-minute task in pairs")], "C", "Then some pairs report back."),
         gap(0, "Slides should have a few key ______ and an image.", ["words"], "Do not read paragraphs aloud."),
         gap(0, "The rehearsal will be in Room ______ on Friday.", ["14", "fourteen"], "At ten o'clock."),
         gap(0, "Technical ______ are the main cause of stress.", ["problems"], "Test the projector and microphone."),
     ]},
    {"title": "Section 4: Lecture on the Olympic Games", "title_mn": "4-р хэсэг: Олимпийн наадмын түүхийн тухай лекц", "minutes": 7, "transcript": S4,
     "voices": {"Lecturer": "en-GB-Chirp3-HD-Fenrir"},
     "instructions": "Questions 31-40: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "31-40: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         gap(0, "The ancient Games were held at ______ in southern Greece.", ["olympia"], "In honour of Zeus."),
         gap(0, "The first event was a short running race called the ______.", ["stadion"], "About 200 metres."),
         gap(0, "A ______ was declared before each Games so that people could travel safely.", ["truce"], "Even if cities were at war."),
         gap(0, "The prize was a wreath of ______ leaves.", ["olive"], "Winners were heroes."),
         gap(0, "The Roman emperor ______ banned the Games.", ["theodosius"], "As a pagan festival."),
         gap(0, "The man who revived the Games was a French ______ called Pierre de Coubertin.", ["aristocrat", "nobleman"], "Campaigned for years."),
         gap(0, "The first modern Games were held in ______ in 1896.", ["athens"], "Fourteen countries."),
         gap(0, "In 1936, the Berlin Games were used as ______ by the German government.", ["propaganda"], "Jesse Owens won four golds."),
         gap(0, "Many host cities have been left with huge ______ and unused buildings.", ["debts", "debt", "costs"], "Cost of hosting; Montreal took thirty years to pay off."),
         gap(0, "The Paralympic Games began as a small sports day for injured ______.", ["soldiers"], "In 1948."),
     ]},
]
