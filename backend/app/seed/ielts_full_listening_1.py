"""Full-length Listening, set 1 (original script, ~3,000 words, 40 questions).

Voices: S1 Receptionist (female, British) + Caller (male); S2 Guide (female, Australian); S3 Hannah (female), Ravi (male),
Dr Lewis (male, British); S4 Lecturer (male, British)."""
from app.seed.ielts_full_reading import ending
from app.seed.ielts_tests_data import gap, mcq, multi

N = 1

S1 = """Receptionist: Good morning, Riverside Community College, evening and weekend courses. How can I help?
Caller: Oh, hello. I saw your leaflet in the library and I'd like to find out about the one-day cookery classes.
Receptionist: Of course. We run several of them throughout the spring. Could I take your name first?
Caller: Yes, it's Daniel Hargreaves.
Receptionist: Sorry, could you spell the surname for me?
Caller: Certainly. It's H, A, R, G, R, E, A, V, E, S.
Receptionist: Thank you, Mr Hargreaves. And a contact number?
Caller: It's my mobile. Oh seven seven double oh, nine one two, four six three.
Receptionist: Let me read that back. Oh seven seven double oh, nine one two, four six three. Is that right?
Caller: Yes, that's it.
Receptionist: Lovely. Now, which class were you interested in? We have Italian, Indian, Thai and a baking day.
Caller: I'd love to do Indian cooking, actually, but my daughter says I should learn something simpler first.
Receptionist: Well, the Indian class is quite advanced, because it covers six different dishes. The Thai one is much more suitable for beginners. You make three dishes, a soup, a curry and a dessert.
Caller: That sounds perfect, then. What exactly do we learn to cook?
Receptionist: You begin with a hot and sour soup, then a green curry, which you prepare from scratch with a paste that you make yourselves, and you finish with a dessert made from coconut and mango. The teacher is a professional chef, and she explains the techniques step by step, so even people who have never cooked before are able to follow.
Caller: I'll put my name down for Thai.
Receptionist: Good. Now, it's held on Saturdays, I'm afraid, and that's the one day when we are very busy.
Caller: Oh dear. I work on Saturdays. Is there any chance of a Sunday?
Receptionist: Let me check the timetable. Yes, we do have one on Sunday the twelfth of May, and there are still some places left.
Caller: Excellent. What time does it start?
Receptionist: The class begins at nine o'clock, but I'm just seeing a note here that says the kitchen is not free until half past, so it has been moved to nine thirty. It finishes at about three in the afternoon, with a break for lunch, which you eat together.
Caller: Good. And how much is it?
Receptionist: The fee is forty pounds, but you'll also be asked to pay five pounds towards ingredients, so the total is forty-five pounds. You pay when you collect your information pack.
Caller: Forty-five, fine. Is there anything I should bring with me?
Receptionist: We provide all the equipment, knives and pans, and recipe sheets. You just need an apron. A lot of people forget that, and then they have to buy one from the college shop, which is rather expensive. Please also wear flat shoes with a closed toe.
Caller: Right, I have an apron already. Where exactly do the classes take place? I've never visited the college.
Receptionist: The cookery school is in the Hartley Building, on the second floor, room 204. Don't go to the ground floor, because that's where the art studios are. If you come by car, the nearest car park is the one behind the library, not the staff car park by the main entrance, which is for permit holders only.
Caller: That's very helpful. One more thing. I'm retired. Do you offer any kind of discount?
Receptionist: We do. People who are over sixty-five and students both pay half price for most courses, but not on the one-day classes, I'm afraid. For these there is a ten per cent discount, which is available to students only, so unfortunately it wouldn't apply in your case.
Caller: I see. Never mind. I'll pay the full amount.
Receptionist: Then I'll book you in, Mr Hargreaves. You'll receive a confirmation email within two days. Is there anything else I can help with?
Caller: No, that's everything. Thank you very much for your help.
Receptionist: You're welcome. We look forward to seeing you in May."""

S2 = """Guide: Good morning, everyone, and welcome to Marsh Creek Nature Reserve. My name is Kate, and I'll be taking you on the introductory walk today. Before we set off, I'd like to give you some information about what you can do during your visit, and a few rules which help us to protect the wildlife.
Let me begin with the activities. As many of you know, the reserve is run by a charity, and so we do charge for some of our activities. The boat trip around the lake is very popular, but it costs six pounds for adults, and you need to book at the shop. Bicycle hire is also available at the entrance, at eight pounds for half a day. There's a photography workshop on Saturday afternoons with a professional, which costs twenty pounds and has to be booked in advance.
But there are plenty of things that are completely free. My guided walk, which you're about to join, runs every morning at ten, and it's open to anyone. We also have pond-dipping for children at the education centre, which is free every weekend and during the school holidays. You borrow the nets and trays at the door, and our volunteers help the children to identify what they find.
Now, a few rules. We would ask all visitors to stay on the marked paths, particularly in spring, because many birds nest on the ground and are very easily disturbed. Dogs are welcome, as long as they are kept on a lead, and there are picnic tables beside the lake, so you're very welcome to have lunch there. You may also buy a bag of seed at the shop, to feed the small birds around the café. What we absolutely ask you not to do is fly drones. I know that some people want to take photographs from above, but the noise frightens the birds, and it has caused geese to leave their nests in the past.
Let me now describe the layout of the reserve, so that you can find the facilities. Please look at the map in front of you. We are standing at the main entrance, at the bottom of the map. A single path leads north from here through the middle of the site, and everything else is signposted from it.
The first building you come to is on your left, just before the lake. It's the one with the green roof, and it's the visitor shop, where you can buy tickets, books, binoculars and bird seed. On the other side of the path, a little way to the east, is the café. To find it, turn right and follow the side path towards the stream. It is the building on the south bank, right beside the little wooden bridge. It serves hot meals until three o'clock, and the cakes are made by volunteers.
If you cross that bridge to the north bank, the first building you reach, straight ahead of you, is the education centre, the large one with the solar panels. That is where school groups meet, and where the pond-dipping takes place.
If you stay on the south bank and walk further east, past the café, the path ends at a covered wooden shelter beside the stream. That is the picnic shelter, which has benches and is useful if it rains.
Now go back to the main path, and continue north, past the lake. On the far side of the lake, to the west, is a small wooden building with a viewing window. That is the bird hide. It's quiet there, and early morning is the best time to see herons and kingfishers. Please keep your voices low when you enter.
Finally, the first-aid room. Many people look for it near the café, but it is actually at the end of the main path, at the very top of the map, in the same building as the staff offices. If you need help, you can ask any volunteer in a green jacket, and they will radio ahead.
There's just one more thing before we set off. Please remember that mobile phone signal is weak in the reserve, so it's a good idea to agree on a meeting place with the people in your group. Now, if you'd like to follow me, we'll start on the path to the lake."""

S3 = """Hannah: Hello, Dr Lewis. Thanks for seeing us. Ravi and I wanted to talk through our group project on community gardens before we start writing it up.
Dr Lewis: Of course. Come in. Remind me, why did you choose that topic, in the end? I remember that you were also thinking about public transport.
Ravi: Well, we did consider it, but we decided on community gardens because there's one just behind the campus, and we could visit it easily. That made it much more practical for us.
Hannah: And, honestly, Ravi has worked in a garden like that since he was a teenager, so he had a lot of knowledge and contacts. That helped us enormously with the interviews.
Dr Lewis: That sounds like a good reason. I'd assumed it might be because of the funding that the council gave to local gardens last year.
Hannah: Actually, the funding didn't affect our decision. We only found out about it later.
Dr Lewis: I see. Now, how have the interviews gone?
Ravi: We spoke to fourteen gardeners, which is a good number, but I think the difficult part is the survey. We sent a questionnaire to residents living near the gardens, to find out what they think of them.
Hannah: The problem is that we only received twenty-six replies, from about three hundred questionnaires. That's far fewer than we expected, so we can't say much with confidence.
Dr Lewis: It's a common problem. Was the questionnaire very long?
Ravi: No, only ten questions. I think the real difficulty is that the online form crashed several times when people tried to open it on their phones, and some people gave up.
Dr Lewis: That's useful to know. Did everyone who took part in the interviews sign a consent form, by the way? The ethics committee will ask about it.
Ravi: Yes, we gave each of them a form to read and sign, and we explained that their names would not be used in the report. Most of them were happy to help, and several of them told us stories that we could never have found in a book.
Dr Lewis: Good. You should mention it in your discussion of limitations. What about the people who responded? Were they a good mixture?
Hannah: They were mainly older people, unfortunately, so the views of young people are missing, but we decided it isn't worth trying again now, because we don't have enough time.
Dr Lewis: Fine. Let's go through the stages of your report, then, and see what you need to do. Start with the introduction.
Ravi: We've written about eleven hundred words, but the word limit for the whole report is five thousand, so it's far too long.
Hannah: We agreed it should be cut down to about six hundred, and we can move the history of the garden into the background section.
Dr Lewis: That's sensible. And the literature review?
Hannah: At the moment it's just a list of the articles we've read, one after another. I think it would be much better organised by theme, such as health, community and the environment.
Dr Lewis: I agree, that would make it much more readable.
Ravi: For the interviews, we have fourteen recordings, and Hannah and I have both been listening to all of them, which is wasteful. I suggested that we divide them, so that we each analyse seven.
Hannah: Yes, and then we compare our notes at the end.
Dr Lewis: Good. The survey results are small, so I wouldn't spend much time on statistics. How do you intend to present them?
Ravi: We thought of using some simple charts, since a table with so few answers wouldn't mean much, and graphs make the patterns easier to see.
Dr Lewis: I agree with that. What about the slides for your presentation?
Hannah: We haven't started yet, though we've talked about keeping them very simple, with only a few words on each, so that the audience listens rather than reads, but we think we should wait until the report is finished. We'll do the slides next week.
Dr Lewis: That seems reasonable. Finally, the conclusion.
Ravi: We don't have much to say about it yet. What we'd like is to include a short case study of one garden, to show how it works in practice. The one near the campus has an interesting story, because it was started on an empty car park.
Dr Lewis: That would make a strong ending. All right. I think you have a clear plan. Send me a draft of the introduction by Friday, and we'll meet again on Monday."""

S4 = """Lecturer: Good afternoon. In today's lecture I'd like to talk about seaweed, a subject which, until quite recently, was rather neglected, but which is now attracting a great deal of interest from scientists, from farmers and from chefs.
First, a point of definition. People often describe seaweed as a sea plant, but strictly speaking that is not correct. Seaweeds belong to a very large and ancient group of organisms called algae, and they differ from true plants in that they have no roots, stems or flowers. They do absorb light in order to make food, which is why they grow only in shallow water, where sunlight can reach them. Scientists usually divide them into three main groups, according to their colour. There are brown seaweeds, red seaweeds and green seaweeds, and the colour depends on the pigments that they contain.
Archaeologists have found evidence of seaweed in the diet of people who lived on the coast of Chile more than fourteen thousand years ago, and it is mentioned in some of the oldest Chinese writings. Seaweed has been eaten by people for thousands of years. Its use is most widespread in East Asia, and the best-known example is nori, the dark sheets of dried red seaweed which are wrapped around rice in sushi. In Japan alone, the farming of seaweed is a very large industry. Closer to home, in Wales, people have traditionally cooked a red seaweed into a paste called laverbread, which is often served at breakfast with bacon.
Why has it become so fashionable? One reason is its nutritional value. Seaweed contains a number of vitamins and minerals, but it is above all an exceptional source of iodine, a substance which our bodies need to produce hormones. In fact, some types contain so much that it is possible to have too much of it, and doctors recommend that people should not eat large amounts of certain kinds on a daily basis.
Even those who never eat it directly probably consume seaweed more often than they imagine. Extracts from seaweed are used as a thickener in ice cream, in yoghurt, in toothpaste and in many other products, because they make the mixture smooth and prevent it from separating. The extracts are also used in cosmetics and in the production of some medicines, for example, the dressings used on burns and wounds.
There is another important use in farming. For centuries, coastal farmers in Ireland and Scotland spread seaweed on their fields as a fertiliser. More recently, researchers have discovered that if a small quantity of one particular red seaweed is added to the food of cattle, the animals produce far less methane, which is a powerful greenhouse gas. Trials in several countries have reported reductions of more than half, although it's not yet clear whether the effect lasts, or how the animals' milk would be affected.
This brings me to the environmental benefits of the plants. Some species grow extraordinarily fast. Giant kelp, a brown seaweed which grows in cool waters along the coast of California, has been recorded growing as much as half a metre in a single day, which is far faster than any land plant. As it grows, it absorbs carbon dioxide from the water, and scientists are investigating whether very large seaweed farms might help to remove carbon from the atmosphere. Kelp forests also provide shelter for fish, shellfish and sea otters, and they protect the coast by absorbing the force of the waves.
However, there are some difficulties. If seaweed is harvested too heavily, the forests may not recover, and the fish and other animals that live among them lose their habitat. A second problem is that farms, if they are built carelessly, may spread diseases or introduce new species into the area. Because the industry is so young, there are as yet few regulations, and many scientists have called for clear rules to protect the sea.
Several companies are even experimenting with packaging made from seaweed, which can be eaten or left to dissolve in water, as an alternative to plastic bottles and wrappers. The first products have appeared in shops, although it will take time before they can compete on price. To sum up, seaweed is a remarkable resource, and its potential is far from fully explored. In the next lecture, we shall look in more detail at how seaweed farms are managed in practice, and I'd like you to read the article on the reading list before then."""

# Map for Section 2: letters A-H mark buildings.
MAP = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 720 420' font-family='Arial, sans-serif' font-size='16'>
<rect width='720' height='420' fill='#f4f8ee'/>
<ellipse cx='225' cy='200' rx='95' ry='60' fill='#bfe0f2' stroke='#6aa7c7'/><text x='225' y='205' text-anchor='middle' fill='#386e8c'>LAKE</text>
<rect x='395' y='40' width='10' height='330' fill='#d9c8a3'/>
<path d='M420 205 H700' stroke='#6aa7c7' stroke-width='14' fill='none'/><text x='640' y='195' fill='#386e8c'>STREAM</text>
<rect x='480' y='188' width='34' height='34' fill='#b98b4e'/><text x='497' y='240' text-anchor='middle' font-size='12'>bridge</text>
<g fill='#fff' stroke='#555'>
<rect x='250' y='290' width='90' height='50'/><rect x='250' y='60' width='90' height='50'/><rect x='350' y='10' width='100' height='34'/>
<rect x='440' y='270' width='90' height='60'/><rect x='440' y='90' width='90' height='60'/><rect x='600' y='250' width='90' height='70'/>
<rect x='600' y='60' width='90' height='60'/><rect x='40' y='165' width='80' height='70'/></g>
<g font-weight='bold' text-anchor='middle'>
<text x='295' y='320'>A</text><text x='295' y='90'>B</text><text x='400' y='33'>C</text><text x='485' y='305'>D</text>
<text x='485' y='125'>E</text><text x='645' y='290'>F</text><text x='645' y='95'>G</text><text x='80' y='205'>H</text></g>
<polygon points='400,408 385,385 415,385' fill='#c0392b'/><text x='400' y='418' text-anchor='middle' font-size='13'>MAIN ENTRANCE</text>
</svg>"""

PLACES = [("A", "A"), ("B", "B"), ("C", "C"), ("D", "D"), ("E", "E"), ("F", "F"), ("G", "G"), ("H", "H")]
ACTIONS = [("A", "Ask for feedback from the tutor"), ("B", "Cut it down"), ("C", "Add a case study"), ("D", "Reorganise it by theme"),
           ("E", "Show the results in charts"), ("F", "Divide the work between them"), ("G", "Leave it until next week"), ("H", "Check the references")]
OPT5 = lambda *t: list(zip("ABCDE", t))

PARTS = [
    {"title": "Section 1: Cookery class enquiry", "title_mn": "1-р хэсэг: Хоолны курсын лавлагаа", "minutes": 8, "transcript": S1, "voices": {"Receptionist": "en-GB-Chirp3-HD-Aoede", "Caller": "en-GB-Chirp3-HD-Charon"},
     "instructions": "Questions 1-10: Complete the booking form. Write ONE WORD AND/OR A NUMBER for each answer.",
     "instructions_mn": "1-10: Бүртгэлийн маягтыг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ба/эсвэл ТОО бичнэ.",
     "questions": [
         gap(0, "Surname: Hargreaves — Name: Daniel ______", ["hargreaves"], "Spelled out letter by letter."),
         gap(0, "Mobile number: 07700 ______", ["912 463", "912463", "912-463"], "Digits read back by the receptionist."),
         gap(0, "Course chosen: ______ cooking", ["thai"], "He first mentions Indian but chooses Thai."),
         gap(0, "Day of the class: ______", ["sunday"], "Saturday is rejected because he works."),
         gap(0, "Start time: ______ (a.m.)", ["9.30", "9:30", "nine thirty", "half past nine", "09.30"], "The time is changed from nine."),
         gap(0, "Total fee: £______", ["45", "forty-five", "forty five"], "£40 plus £5 for ingredients."),
         gap(0, "Bring: an ______ (the college shop sells them, but they are expensive)", ["apron"], "Equipment is provided."),
         gap(0, "Room 204, on the ______ floor of the Hartley Building", ["second", "2nd"], "Not the ground floor."),
         gap(0, "Nearest car park: behind the ______", ["library"], "Not the staff car park."),
         gap(0, "A ten per cent discount is available to ______ only", ["students", "student"], "He is retired, so it does not apply."),
     ]},
    {"title": "Section 2: Nature reserve introduction", "title_mn": "2-р хэсэг: Байгалийн цогцолборт газрын танилцуулга", "minutes": 8, "transcript": S2, "voices": {"Guide": "en-AU-Chirp3-HD-Leda"}, "figure_svg": MAP,
     "instructions": "Questions 11-14: Choose TWO letters, A-E.  Questions 15-20: Label the map. Choose the correct letter, A-H, next to the places.",
     "instructions_mn": "11-14: Хоёр үсгийг (A-E) сонгоно уу.  15-20: Газрын зургийг тэмдэглэнэ үү. Газар бүрт зөв үсгийг (A-H) сонгоно уу.",
     "questions": [
         *multi(0, "n1", "Which TWO activities at the reserve are free?",
                OPT5("a boat trip on the lake", "a guided walk", "pond-dipping for children", "bicycle hire", "a photography workshop"), "BC",
                "The walk and pond-dipping are free; the others are charged."),
         *multi(0, "n2", "Which TWO things are visitors asked NOT to do?",
                OPT5("leave the marked paths", "fly drones", "bring dogs", "eat lunch by the lake", "feed any birds"), "AB",
                "Dogs on a lead, picnics and feeding small birds are allowed."),
         ending(0, "Visitor shop", PLACES, "A", "On the left, just before the lake."),
         ending(0, "Café", PLACES, "D", "On the south bank, beside the bridge."),
         ending(0, "Bird hide", PLACES, "H", "On the far, west, side of the lake."),
         ending(0, "Education centre", PLACES, "E", "Cross the bridge to the north bank, straight ahead."),
         ending(0, "Picnic shelter", PLACES, "F", "East along the south bank, past the café."),
         ending(0, "First-aid room", PLACES, "C", "At the end of the main path."),
     ]},
    {"title": "Section 3: Student project discussion", "title_mn": "3-р хэсэг: Оюутны төслийн хэлэлцүүлэг", "minutes": 7, "transcript": S3, "voices": {"Hannah": "en-GB-Chirp3-HD-Kore", "Ravi": "en-GB-Chirp3-HD-Puck", "Dr Lewis": "en-AU-Chirp3-HD-Orus"},
     "instructions": "Questions 21-24: Choose TWO letters, A-E.  Questions 25-30: What do the students decide to do about each stage of their report? Choose SIX answers from the box and write the correct letter, A-H, next to Questions 25-30.",
     "instructions_mn": "21-24: Хоёр үсгийг (A-E) сонгоно уу.  25-30: Оюутнууд тайлангийн үе шат бүрт юу хийхээр шийдсэн бэ? Хайрцгаас зургаан хариулт сонгож A-H үсгийг 25-30 дугаарын дэргэд бичнэ үү.",
     "questions": [
         *multi(0, "n3", "Which TWO reasons do the students give for choosing community gardens?",
                OPT5("There is one near the campus.", "Their tutor suggested it.", "The council gave funding to gardens.", "A lot of data was already available.", "Ravi has experience of working in one."), "AE",
                "Proximity and Ravi's experience; funding was not a reason."),
         *multi(0, "n4", "Which TWO problems did they have with their survey?",
                OPT5("Very few people replied.", "The questions were too long.", "They contacted the wrong age group.", "The online form crashed on phones.", "They ran out of time to write it."), "AD",
                "Only twenty-six replies and technical failures on phones."),
         ending(0, "Introduction", ACTIONS, "B", "Cut it down to about 600 words."),
         ending(0, "Literature review", ACTIONS, "D", "Organise it by theme."),
         ending(0, "Interviews", ACTIONS, "F", "Each analyses seven recordings."),
         ending(0, "Survey results", ACTIONS, "E", "Use simple charts."),
         ending(0, "Presentation slides", ACTIONS, "G", "Wait until the report is finished."),
         ending(0, "Conclusion", ACTIONS, "C", "A short case study of one garden."),
     ]},
    {"title": "Section 4: Lecture on seaweed", "title_mn": "4-р хэсэг: Далайн ургамлын тухай лекц", "minutes": 7, "transcript": S4, "voices": {"Lecturer": "en-GB-Chirp3-HD-Puck"},
     "instructions": "Questions 31-40: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "31-40: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         gap(0, "Seaweeds belong to a group of organisms called ______.", ["algae"], "Not true plants."),
         gap(0, "The three groups of seaweed are divided according to their ______.", ["colour", "color"], "Brown, red and green."),
         gap(0, "In sushi, rice is wrapped in dried red seaweed called ______.", ["nori"], "Japan."),
         gap(0, "In Wales, a red seaweed is cooked into a paste called ______.", ["laverbread"], "Served at breakfast."),
         gap(0, "Seaweed is an exceptional source of ______.", ["iodine"], "Needed for hormones."),
         gap(0, "Extracts from seaweed are used as a ______ in ice cream and toothpaste.", ["thickener"], "Makes the mixture smooth."),
         gap(0, "Adding red seaweed to the food of ______ reduces the methane they produce.", ["cattle", "cows"], "Farming use."),
         gap(0, "Giant kelp has been recorded growing half a metre in a single ______.", ["day"], "Environmental benefits."),
         gap(0, "As it grows, seaweed absorbs carbon ______ from the water.", ["dioxide"], "Climate."),
         gap(0, "If seaweed is harvested too heavily, fish lose their ______.", ["habitat", "habitats"], "Difficulties."),
     ]},
]
