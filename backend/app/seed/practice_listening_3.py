"""IELTS Practice, Practice Test 3: Listening (original script, 40 questions).

Voices: S1 Manager (female, British) + Caller (male); S2 Presenter (female, Australian); S3 Owen (male), Tara (female), Dr Kemp (male);
S4 Lecturer (female, British)."""
from app.seed.ielts_full_reading import ending
from app.seed.ielts_tests_data import gap, mcq

S1 = """Manager: Hello, Lakeside Boathouse, Sandra speaking.
Caller: Oh, hello. I'm looking for somewhere to hold a party, and a friend told me that you rent out your main hall.
Manager: That's right, we do. What sort of party is it?
Caller: It's for my parents. They'll have been married for forty years in September, and we want to surprise them.
Manager: Oh, how lovely. And your name is?
Caller: Daniel Whitlock. That's W, H, I, T, L, O, C, K.
Manager: Thank you, Mr Whitlock. And do you have a date in mind?
Caller: Their anniversary's actually on Wednesday the sixteenth, but nobody could come in the middle of the week. So we'd like the Saturday after that, the nineteenth of September.
Manager: Let me have a look. We've got a wedding on the twelfth and another on the twenty-sixth, but yes, the nineteenth is free. How many guests are you expecting?
Caller: We've invited ninety, but some of them live abroad, so I'd say about seventy-five will come.
Manager: That's fine. The hall holds a hundred and twenty, so you'll have plenty of space for dancing. And is it for the evening?
Caller: Yes. From about six o'clock until midnight, if that's possible.
Manager: I'm afraid all music has to stop at eleven, because of our neighbours. But you can stay until half past to clear up.
Caller: OK, eleven o'clock. That's probably late enough for my parents anyway. What does it cost?
Manager: On a Saturday evening it's three hundred and ninety pounds. That includes the tables and chairs, and the use of the kitchen.
Caller: Three hundred and ninety. And do you provide the food as well?
Manager: We don't do it ourselves, but there are two or three local companies that we work with. The one I'd recommend is called Green Olive. They do wonderful buffets, and they're very reasonable.
Caller: Green Olive. I'll look them up. Actually, my sister's going to make the cake, so we'd just need the main meal.
Manager: That shouldn't be a problem. Now, there's also the terrace, which looks over the lake. If the weather's good, people love having their drinks out there. It's an extra fifty pounds, but it's worth it for the view.
Caller: Oh, yes, let's have that. My father proposed to my mother beside that lake, so it would mean a lot to them.
Manager: How romantic! Then you might be interested in one other thing. We've got an old wooden boat, which we decorate with flowers. For thirty pounds, one of our staff could take your parents out for a trip before the party starts.
Caller: What a wonderful idea. It would also give the guests time to arrive without being seen.
Manager: Exactly. That's what people usually do.
Caller: Let's book that too, then. Now, some of our guests are quite elderly. Is there anything I should know about access?
Manager: The hall's all on one level, so that's easy. But the car park is at the top of the hill, about three hundred metres away, and the path is steep. What we suggest is that you drive the older guests down to the door, and then go back up to park. Or we can lend you a wheelchair, if you let us know in advance.
Caller: That would be useful for my grandmother. Could you put us down for one?
Manager: Of course. Now, decorations. You're welcome to put up whatever you like, balloons and so on, but we don't allow candles, I'm afraid. It's an old wooden building, and the insurance company won't let us.
Caller: That's fine. We were going to have photographs, actually. Lots of them, from when they were young. Do you have anything we could use to show them?
Manager: There's a big screen, and you can connect a laptop to it. You'd have to bring your own laptop, though.
Caller: No problem. And what do I need to do to book?
Manager: If you could pay a deposit of a hundred pounds by the end of this week, then the rest is due a month before the party. I'd also suggest that you come and see the place, if you haven't already. I'm here every day except Monday.
Caller: Could I come on Thursday? I finish work at four.
Manager: Thursday's fine. Shall we say a quarter to five?
Caller: Perfect. A quarter to five on Thursday. Who should I ask for?
Manager: Just ask for me, Sandra. I'm in the office, which is on the left as you come in, just past the café.
Caller: Great. Thank you so much for your help. I'm really looking forward to it now."""

S2 = """Welcome back to Weekend Outdoors, with me, Kerry Blake. If you're looking for somewhere new to walk or cycle this spring, I've got just the thing for you. Yesterday I spent the day on the Marsden Line, a brand new path that follows the route of an old railway, and I thoroughly recommend it.

First, a bit of background. The railway was built in eighteen sixty-eight. You might think that it was for the tourists who came to this part of the coast in summer, but they only started using it much later. It was built to carry stone from the quarries at Marsden down to the port, and it went on doing that for almost a hundred years. The last train ran in nineteen sixty-four, when it became cheaper to use lorries. After that the tracks were taken up and sold, and nature took over.

The idea of turning it into a path came from a retired teacher called Joan Pickering. She noticed that children in her village couldn't cycle to school because the main road was too dangerous, and she realised that the old line went right past the school gates. It took her eleven years to persuade all the landowners to agree. She told me that raising the money had been easy in comparison.

The path is eighteen kilometres long, and it's almost completely flat, because of course trains can't climb steep hills. That makes it suitable for families, and for people who haven't been on a bicycle for years. The surface is good, too, except for a short section near the river, which gets muddy after heavy rain. Dogs are welcome, but they need to be on a lead between March and July, when birds are nesting on the ground.

If you don't have a bicycle, you can hire one at the old station in Marsden. They've got all sizes, and electric ones as well. My advice is to reserve it online, as I saw several people who were turned away. It costs fifteen pounds for the day, and helmets are included.

Now, let me take you along the route and tell you about some of the highlights. We'll begin at Marsden and go towards the sea.

Two kilometres from the start you'll come to Black Hill Tunnel. It's four hundred metres long and it curves in the middle, so for a while you can't see either end. There are lights, but it's always cold in there, even on the hottest day, so take a jacket. If you stand still, you may hear the bats, which live in the roof.

After that comes the Ashbrook Viaduct, that's a high bridge with nine arches, and it's the most photographed spot on the line. From the top you can see right across the valley to the mountains. I'd go early in the day if I were you, because by the afternoon the sun will be in your eyes.

The next stop is Linton Station. The building was a ruin until two years ago, but a local couple have restored it, and they're now running it as a café. The cheese scones are out of this world. It's the only place on the route where you can buy anything to eat, so don't make the mistake of cycling past, as I nearly did.

A little further on you'll see a sign for Fenton Wood. You have to leave your bicycle by the gate and go in on foot. It's worth the effort at any time, but if you go at the beginning of May, you'll find the ground covered with bluebells, and the smell is wonderful.

Then there's Carr Lock, where the path crosses the canal. A volunteer called Bill is there most weekends, and he'll show you how the lock gates work. If there's a boat coming through, he'll even let you help to open them. My children thought it was the best part of the whole day.

And finally, you'll reach Sandy Point, where the line used to end. The old signal box has been turned into a tiny museum, with photographs and railway uniforms, and you can listen to recordings of people who used to work on the trains. It's free, but it's run by volunteers, so do put something in the box.

From Sandy Point, you can either cycle back or take the bus. The number forty has space for six bicycles, and it goes once an hour. There's a map on our website, and if you do go, please send us your pictures. We'll show the best ones on next week's programme."""

S3 = """Dr Kemp: Owen, Tara, good to see you. You're doing your project on food labels, aren't you? Remind me what made you choose that.
Tara: It was me, really. My brother's allergic to nuts, so I've spent half my life reading labels in supermarkets. I kept thinking how hard they were to understand.
Owen: And I'd just read an article about sugar in breakfast cereals, so it seemed like a good combination.
Dr Kemp: Good. And you've finished collecting your data?
Tara: Yes, last week. We did it in two parts. First we looked at the labels themselves. We examined eighty products, and then we interviewed shoppers.
Dr Kemp: How did you select the products?
Owen: Originally we wanted to choose them at random. But then we'd have ended up with a lot of things like rice and salt, which don't really make any claims. So we only took products which said something about health on the front of the packet, like "low fat" or "high in fibre".
Dr Kemp: That's sensible, as long as you say so clearly. And what did you find?
Tara: The biggest surprise for me was the portion size. The front of the packet says, for example, a hundred and fifty calories per portion. But then you turn it over and find that the portion is only thirty grams. Nobody eats thirty grams of cereal!
Owen: We weighed what our friends normally have for breakfast, and it was more than twice that.
Dr Kemp: Excellent. That's a simple test, but it's a very effective one. I'd put that near the beginning of your presentation. What about the low-fat products?
Owen: Well, I'd assumed that they'd be more expensive than the ordinary ones, but there was hardly any difference. What we did find was that many of them contained more sugar. When the manufacturers take out the fat, the food doesn't taste of much, so they put something else in.
Dr Kemp: Yes, that's been shown in other studies as well, so make sure you mention those. Now, tell me about the interviews. How did they go?
Tara: Not as well as we'd hoped. We stood outside a supermarket on a Friday evening, and nobody wanted to stop. They were all in a hurry to get home.
Owen: So we went back on Sunday morning, and it was completely different. We spoke to sixty people in three hours.
Dr Kemp: And what did you ask them?
Tara: We showed them two packets and asked them which was healthier. And then we asked how they'd decided. Most people said they always read the information on the back. But when we watched them, hardly any of them actually turned the packet over.
Dr Kemp: Now that is interesting. There's a difference between what people say and what they do. How do you explain it?
Owen: We think they were embarrassed. They know that they ought to read it, so they say they do.
Dr Kemp: That's quite likely. So what did they base their decision on?
Tara: Mostly the colour. If the packet was green, they thought the food was healthy. One woman said it just looked more natural.
Dr Kemp: Good. I'd like to see that in a chart. Now, let's think about your recommendations. What would you change?
Owen: Some countries have a system with traffic lights, you know, red, amber and green, for fat, sugar and salt. When we showed that to people, nearly everyone understood it immediately.
Dr Kemp: It has its critics, though.
Tara: Yes, because things like cheese and olive oil get a red light, although they're good for you in small amounts. We thought we'd discuss that. But we still think it's better than what we've got now.
Dr Kemp: Fine. As long as you present both sides. Now, let's plan the presentation. You've got fifteen minutes, so you'll have to be selective. How do you want to begin?
Owen: I thought we could hand out some packets to the audience, and ask them to find out how much sugar there is. Then they'd see for themselves how difficult it is.
Dr Kemp: I love that. It'll wake everybody up. But set a time limit, one minute, or you'll never get their attention back.
Tara: Then I'll explain our method. I won't spend long on that.
Dr Kemp: No, one slide is enough. After that, go straight to the results. What about the ending?
Owen: Our recommendations, and then questions.
Dr Kemp: Good. Prepare for the questions, because that's where students often lose marks. Somebody's bound to ask who paid for the research you mention. If a study was funded by a sugar company, you should know that.
Tara: We hadn't thought of that. We'll check every source.
Dr Kemp: And practise with a clock. Last year one group had to stop before they'd even got to their conclusion. Oh, and Owen, try to look at the audience, not at the screen. You did that in the last presentation.
Owen: I know. I was nervous. I'll put my notes on small cards this time.
Dr Kemp: That'll help. Right, I think you're in good shape. See you both on the ninth."""

S4 = """Good afternoon, everyone. When we think about the forces that shape our planet, we think of oceans, volcanoes and ice. We don't often think of dust. We regard it as a nuisance, something to be wiped off a shelf. But today I hope to convince you that dust, and in particular the dust that blows out of the world's deserts, is of enormous importance to life on Earth.

Let me begin with some numbers. Every year, around two billion tonnes of dust rise into the atmosphere, and more than half of it comes from a single place, the Sahara. The individual grains are extremely small. Anything larger than a grain of sand soon falls back to the ground, but the finest particles, which are much thinner than a human hair, can stay in the air for a week or more, and in that time they may travel thousands of kilometres.

One of the richest sources is an area in Chad called the Bodélé Depression. Six thousand years ago this was the bottom of an enormous lake, as big as Germany. When the climate became drier, the lake disappeared, and it left behind the remains of countless tiny water plants. The dust there is made of those remains, and that makes it unusually light. The area also lies between two ranges of mountains, and these squeeze the wind and make it blow faster. On about a hundred days a year, there's a dust storm in the Bodélé.

So where does it all go? A large part of it is carried west, across the Atlantic, and some of it falls on the Amazon rainforest. Now, you may imagine that the soil of the rainforest must be rich, since so much grows there. In fact, it's surprisingly poor. The heavy rain is constantly washing the minerals out of it and into the rivers. The most important of these minerals is phosphorus, which plants can't live without. Using satellites, scientists have calculated that about twenty-two thousand tonnes of phosphorus arrive in the Amazon every year in dust from Africa. And, remarkably, that's almost exactly the amount which is lost through rain and flooding. So one of the greenest places on Earth depends on one of the driest.

Dust feeds the ocean too. Large areas of the sea contain very little life, not because they're too cold or too dark, but because they lack iron. When desert dust falls on the water, it provides that iron, and within days there's a sudden growth of tiny plants, which can be seen from space as a green cloud. These plants are the food on which all other sea creatures depend, and as they grow, they also take in carbon dioxide from the atmosphere. In this way, dust may help to cool the planet.

Its influence on the weather is more complicated. Bright dust reflects sunlight back into space, and that has a cooling effect. But when dust settles on snow, it makes the surface darker, and so the snow takes in more heat and melts earlier in the year. In the mountains of Colorado, this can happen as much as a month sooner than normal, which causes serious problems for farmers, who rely on the water in summer. There's evidence, too, that dry, dusty air from the Sahara can prevent hurricanes from forming over the Atlantic.

Of course, dust isn't always welcome. In West Africa, the dusty season is linked with outbreaks of disease, and doctors in the Caribbean have noticed that more children come to hospital with asthma when there's African dust in the air. It can damage engines, and it can close airports. And we shouldn't forget what happens when people treat the land badly. In the nineteen thirties, farmers on the Great Plains of the United States had ploughed up the grass that held the soil in place. Then came several years without rain. The soil simply blew away, in storms so thick that people couldn't see their own hands, and hundreds of thousands of families had to leave their homes.

How do we know about the dust of the past? The best evidence comes from ice. In Greenland and Antarctica, each year's snow is buried by the next, and any dust that fell with it is trapped. By drilling down, scientists can read this record like the pages of a book. It shows that during the last ice age the air contained far more dust than it does today, because the world was drier and windier, and there were fewer plants to hold down the soil.

What about the future? This is one of the great uncertainties. As the climate changes, some deserts may grow and produce more dust. Others may receive more rain, and turn green. Either way, the consequences will be felt on the other side of the world.

Next time, we'll look at how these particles are tracked by satellite."""

SIGHTS = [("A", "You can take part in an activity here."), ("B", "It is the only place that sells food."), ("C", "It is best to visit in the morning."), ("D", "You should bring warm clothes."),
          ("E", "You can hear about the working lives of railway staff."), ("F", "Bicycles are not allowed here."), ("G", "It is closed in winter.")]

PARTS = [
    {"title": "Section 1: Booking a party venue", "title_mn": "1-р хэсэг: Үдэшлэгийн танхим захиалах", "minutes": 8, "transcript": S1,
     "voices": {"Manager": "en-GB-Chirp3-HD-Aoede", "Caller": "en-GB-Chirp3-HD-Puck"},
     "instructions": "Questions 1-10: Complete the booking form. Write ONE WORD AND/OR A NUMBER for each answer.",
     "instructions_mn": "1-10: Захиалгын маягтыг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ба/эсвэл ТОО бичнэ.",
     "questions": [
         gap(0, "Name of caller: Daniel ______", ["whitlock"], "He spells it: W-H-I-T-L-O-C-K."),
         gap(0, "Date of party: ______ September", ["19", "19th", "nineteenth", "the nineteenth"], "The Saturday after the anniversary, which is on the sixteenth."),
         gap(0, "Expected number of guests: ______", ["75", "seventy-five", "seventy five"], "Ninety people were invited, but some live abroad."),
         gap(0, "Music must stop at: ______ p.m.", ["11", "eleven", "11.00", "eleven o'clock"], "Because of the neighbours."),
         gap(0, "Cost of hall: £______", ["390", "three hundred and ninety"], "On a Saturday evening."),
         gap(0, "Recommended food company: Green ______", ["olive"], "They do buffets."),
         gap(0, "Extra area to be hired: the ______", ["terrace"], "It looks over the lake and costs £50."),
         gap(0, "Before the party: a trip in a ______ for the parents", ["boat"], "An old wooden boat decorated with flowers."),
         gap(0, "Item to be borrowed: a ______", ["wheelchair"], "For Daniel's grandmother."),
         gap(0, "Not allowed in the hall: ______", ["candles"], "It is an old wooden building."),
     ]},
    {"title": "Section 2: Radio report on a new path", "title_mn": "2-р хэсэг: Шинэ замын тухай радио нэвтрүүлэг", "minutes": 8, "transcript": S2,
     "voices": {"Presenter": "en-AU-Chirp3-HD-Zephyr"},
     "instructions": "Questions 11-14: Choose the correct letter, A, B or C.  Questions 15-20: What does the speaker say about each place on the route? Choose the correct letter, A-G (one letter is not needed).",
     "instructions_mn": "11-14: Зөв үсгийг (A, B эсвэл C) сонгоно уу.  15-20: Замын дагуух газар бүрийн талаар юу хэлж байна вэ? Зөв үсгийг (A-G) сонгоно уу. Нэг үсэг илүү.",
     "questions": [
         mcq(0, "Why was the railway originally built?", [("A", "to bring tourists to the coast"), ("B", "to transport stone"), ("C", "to take children to school")], "B", "From the quarries at Marsden to the port. Tourists used it much later."),
         mcq(0, "What was the hardest part of Joan Pickering's work?", [("A", "raising the money"), ("B", "removing the old tracks"), ("C", "getting permission from landowners")], "C", "It took eleven years. The money was easy in comparison."),
         mcq(0, "What does the speaker say about the path?", [("A", "Dogs must be on a lead at certain times."), ("B", "It has some steep hills."), ("C", "It is muddy for most of its length.")], "A", "Between March and July, when birds are nesting. It is almost completely flat."),
         mcq(0, "What advice does the speaker give about hiring a bicycle?", [("A", "Bring your own helmet."), ("B", "Choose an electric one."), ("C", "Book before you go.")], "C", "Several people were turned away."),
         ending(0, "Black Hill Tunnel", SIGHTS, "D", "It is always cold, so take a jacket."),
         ending(0, "Ashbrook Viaduct", SIGHTS, "C", "In the afternoon the sun is in your eyes."),
         ending(0, "Linton Station", SIGHTS, "B", "The café is the only place to buy anything to eat."),
         ending(0, "Fenton Wood", SIGHTS, "F", "You leave your bicycle by the gate."),
         ending(0, "Carr Lock", SIGHTS, "A", "Visitors can help to open the lock gates."),
         ending(0, "Sandy Point", SIGHTS, "E", "The museum has recordings of people who worked on the trains."),
     ]},
    {"title": "Section 3: Project on food labels", "title_mn": "3-р хэсэг: Хүнсний шошгоны төсөл", "minutes": 7, "transcript": S3,
     "voices": {"Dr Kemp": "en-GB-Chirp3-HD-Charon", "Tara": "en-GB-Chirp3-HD-Leda", "Owen": "en-AU-Chirp3-HD-Fenrir"},
     "instructions": "Questions 21-26: Choose the correct letter, A, B or C.  Questions 27-30: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "21-26: Зөв үсгийг (A, B эсвэл C) сонгоно уу.  27-30: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         mcq(0, "Why did Tara suggest this topic?", [("A", "She had read an article about sugar."), ("B", "She works in a supermarket."), ("C", "A member of her family has an allergy.")], "C", "Her brother is allergic to nuts. Owen had read the article."),
         mcq(0, "How did the students choose the products?", [("A", "They chose them at random."), ("B", "They took products with health claims."), ("C", "They took the cheapest products.")], "B", "Only products which said something about health on the front."),
         mcq(0, "What did they discover about portion sizes?", [("A", "They were smaller than what people really eat."), ("B", "They were not shown on the packet."), ("C", "They were the same for all products.")], "A", "Friends ate more than twice the thirty grams on the packet."),
         mcq(0, "What was true of many low-fat products?", [("A", "They cost more than others."), ("B", "They tasted better than others."), ("C", "They contained more sugar than others.")], "C", "There was hardly any difference in price."),
         mcq(0, "What problem did they have with the first interviews?", [("A", "It was raining."), ("B", "People had no time."), ("C", "The supermarket asked them to leave.")], "B", "On Friday evening people were in a hurry to get home."),
         mcq(0, "What did the interviews show about most shoppers?", [("A", "They did not do what they said they did."), ("B", "They could not read the small letters."), ("C", "They were not interested in health.")], "A", "They said they read the back of the packet, but few turned it over."),
         gap(0, "Shoppers mostly judged a product by the ______ of its packet.", ["colour", "color"], "Green packets were thought to be healthy."),
         gap(0, "A traffic light system gives a red light to foods such as ______ and olive oil.", ["cheese"], "Although they are good for you in small amounts."),
         gap(0, "At the start of the presentation, the audience will look for the amount of ______ in some products.", ["sugar"], "They will have one minute."),
         gap(0, "Owen will write his notes on small ______.", ["cards", "card"], "So that he can look at the audience."),
     ]},
    {"title": "Section 4: Lecture on desert dust", "title_mn": "4-р хэсэг: Цөлийн тоосны тухай лекц", "minutes": 7, "transcript": S4,
     "voices": {"Lecturer": "en-GB-Chirp3-HD-Kore"},
     "instructions": "Questions 31-40: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "31-40: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         gap(0, "The Bodélé Depression in Chad was once the bottom of a ______.", ["lake"], "Six thousand years ago."),
         gap(0, "The wind there is made stronger by ______ on both sides.", ["mountains"], "They squeeze the wind."),
         gap(0, "Minerals in the soil of the Amazon are washed away by ______.", ["rain"], "The soil is surprisingly poor."),
         gap(0, "African dust brings the Amazon the ______ that its plants need.", ["phosphorus"], "About twenty-two thousand tonnes a year."),
         gap(0, "Many parts of the ocean have little life because they lack ______.", ["iron"], "Desert dust provides it."),
         gap(0, "Dust causes ______ to melt earlier, which creates problems for farmers.", ["snow"], "The darker surface takes in more heat."),
         gap(0, "Dry air from the Sahara may stop ______ from forming.", ["hurricanes"], "Over the Atlantic."),
         gap(0, "In the Caribbean, African dust is linked with ______ in children.", ["asthma"], "More children come to hospital."),
         gap(0, "In the 1930s, American farmers had removed the ______ that protected the soil.", ["grass"], "They ploughed it up, and the soil blew away."),
         gap(0, "Information about dust in the past comes from ______ in Greenland and Antarctica.", ["ice"], "Each year's snow traps the dust that fell with it."),
     ]},
]
