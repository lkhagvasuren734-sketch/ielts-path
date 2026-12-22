"""IELTS Practice, Practice Test 1: Listening (original script, 40 questions).

Voices: S1 Agent (female, British) + Customer (male); S2 Coordinator (female, Australian); S3 Dr Ferris (male), Priya (female), Callum (male);
S4 Lecturer (female, British)."""
from app.seed.ielts_full_reading import ending
from app.seed.ielts_tests_data import gap, mcq

S1 = """Agent: Good morning, Swift Removals, this is Janet speaking. How can I help?
Customer: Oh, hello. I'm moving house next month and I'd like to get a price from you, please.
Agent: Of course. I'll need to take a few details first. Could I have your full name?
Customer: Yes, it's Robert Pemberton. That's P, E, M, B, E, R, T, O, N.
Agent: Thank you, Mr Pemberton. And what's the best number to reach you on?
Customer: My mobile. It's oh seven eight one, double four six, two nine three.
Agent: Oh seven eight one, double four six, two nine three. Lovely. Now, where are you moving from?
Customer: From a flat in the city centre. The address is seventeen, Marlow Street.
Agent: And is that on the ground floor?
Customer: I'm afraid not. It's on the third floor, and I should warn you that there isn't a lift. There used to be one, but it's been out of order for so long that they've closed it off completely.
Agent: That's all right, but it does mean we'd send three men rather than two. And where are you going to?
Customer: A village called Ashby. It's about forty kilometres away. We've bought a small cottage there.
Agent: How nice. And what date were you thinking of?
Customer: Well, we get the keys on Friday the twelfth of March, so originally I wanted to move that weekend, but the electrician is coming in first. So it'll have to be the following Thursday, which is the eighteenth.
Agent: The eighteenth of March. Let me see. Yes, we've got a van free. To be honest, a weekday is a good choice, because it's ten per cent cheaper than a Saturday. We'd be with you at half past eight in the morning, if that's not too early.
Customer: No, that's perfect. The earlier the better.
Agent: Now, I need to know roughly what you've got. How many rooms are there?
Customer: Four, if you count the kitchen. There's the usual furniture, beds, a sofa, a dining table and so on. We're giving the wardrobes to my brother, so you won't have to worry about those.
Agent: And is there anything especially heavy, or anything that needs special care?
Customer: Yes, there is one thing. My wife has a piano. It's an upright one, not a grand, but it still weighs a great deal.
Agent: Right, I'm glad you mentioned that. We'll need to bring some special equipment to get it down the stairs, and there's an extra charge of sixty pounds, I'm afraid.
Customer: I expected something like that. And what about parking? The street's very narrow, and it's residents only.
Agent: In that case you'll need to get a permit from the council. We can't do that on your behalf, unfortunately, as it has to be the person who lives there. But it's easy, you can do it online, and it takes about five working days.
Customer: OK, I'll make a note of that. Permit, from the council.
Agent: Now, will you be doing the packing yourselves, or would you like us to do it?
Customer: How much does it cost if you do it?
Agent: For a flat of that size, it's a hundred and forty pounds, and we'd come the day before.
Customer: Hmm. I think we'll do most of it ourselves to save money. But would it be possible for you to pack just the glasses? My wife collects antique ones, and I'd be terrified of breaking them.
Agent: Yes, absolutely. We can do a partial packing service. I'd say thirty-five pounds for that.
Customer: Great, let's do that then.
Agent: And we supply cardboard boxes too. You can have twenty-five free of charge, and after that they're two pounds each. We'll deliver them next week.
Customer: Twenty-five should be plenty. We've already got quite a few from the supermarket.
Agent: Good. Now, insurance. Our standard policy covers your belongings up to ten thousand pounds, and that's included in the price. If you think your things are worth more than that, you can pay for extra cover.
Customer: No, ten thousand is more than enough.
Agent: Then the total, with the piano and the glasses, comes to five hundred and eighty pounds. I'll send you a written quotation by email this afternoon. If you're happy with it, just reply, and pay a deposit of a hundred pounds to confirm the booking.
Customer: And if we have to change the date?
Agent: That's fine, as long as you give us seven days' notice. Otherwise you'd lose the deposit. Oh, and one more thing. May I ask how you heard about us?
Customer: Actually, it was a neighbour who recommended you. You moved her daughter last summer, and she said you were very careful.
Agent: That's always nice to hear. Well, thank you for calling, Mr Pemberton, and I'll get that email off to you today.
Customer: Thank you very much. Goodbye."""

S2 = """Hello, everybody, and thanks for giving up your evening. It's wonderful to see so many volunteers here. My name's Megan Doyle, and I'm the volunteer coordinator for this year's Riverside Festival. Tonight I want to give you some background, explain a few changes, and then tell you about the different teams, so that you can decide where you'd like to help.

First, a little history. Many people think the festival was started by the town council to attract tourists, but in fact it began with a group of local musicians, who had nowhere to perform and decided to put on a concert on the river bank. That was in nineteen ninety-four, and about two hundred people came. The council only became involved ten years later, and it still doesn't run the event, although it does lend us the land. Last year we welcomed eighteen thousand visitors over the three days, and we expect a similar number this time.

So, what's different this year? You'll be pleased to hear that the music stages are staying where they were, and ticket prices haven't gone up either. The big change is that we're no longer selling any drinks in plastic cups. Visitors will pay a one-pound deposit for a cup that can be washed and used again, and they'll get their pound back when they return it. We tried this on a small scale last year in the children's area, and it reduced the amount of rubbish by almost half.

Now, a question that I'm always asked is what volunteers get in return. I'm afraid we can't pay you, and we're not able to offer free tickets to your friends or family, which some festivals do. But each volunteer who completes three shifts will receive a free pass for the whole weekend, and there's a hot meal during every shift. You'll also get a T-shirt, which you must wear while you're on duty, so that visitors can recognise you.

Before you start, you have to attend one training session. These will be held on the two Saturdays before the festival, and you only need to come to one of them. We've cut them down from a full day to two hours, and most of that time is spent on what to do in an emergency. The rest you'll learn from your team leader. If you miss the training, I'm sorry, but you won't be able to work, because our insurance doesn't allow it.

Right, let me tell you about the teams. There are six areas where we need people.

The first is the information tent. This is for those of you who know the town well, because visitors will ask you about everything from bus times to the nearest bank. It would really help if you speak another language as well, since we get a lot of visitors from abroad.

Next, there's the car park. It isn't glamorous, but it's vital. You'll be outdoors in all weathers, and you'll be standing up for the entire shift, so please only put your name down if you're reasonably fit.

Then there's the children's area. We're looking for people who are patient and creative, who can help with face painting and games. By law, everyone in this team has to have an official background check, and these take about four weeks, so please hand in your form tonight if you're interested.

The fourth is the stage crew. They help the bands to set up their equipment. You don't need any technical knowledge, as our engineers will tell you what to do, but this is the team that finishes last. You'll often still be working at one in the morning, so think about how you'll get home.

After that, we have the recycling team. They collect cups and sort the rubbish. This year we've decided to pair up new volunteers with somebody who's done the job before, so it's an ideal choice if this is your first festival and you're feeling a bit nervous.

And finally, the ticket gate. You'll be scanning tickets and checking bags. It's extremely busy between ten and twelve in the morning, and then it's rather quiet. Because of that, the shifts here are only three hours long, compared with five for the other teams, so it might suit those of you who have other commitments.

If you'd like to sign up, there are forms on the table by the door. Write down your first and second choice, and I'll contact you by email before the end of the month. And please don't forget to tell us about any medical conditions. Now, before we have some tea, are there any questions?"""

S3 = """Dr Ferris: Come in, both of you. Have a seat. So, this is about your design project, the old library building on campus, isn't it? How's it going?
Priya: Quite well, I think. We've visited the building three times now, and we've measured all the rooms.
Callum: Although I must admit that the first visit was a bit of a waste of time. We hadn't asked for the key to the upper floor, so we could only see half of it.
Dr Ferris: Well, you'll remember that next time. And what was your first impression?
Priya: I'd expected it to be in terrible condition, because it's been empty for six years. But the structure's actually in good shape. What struck me was how dark it is. The windows are tiny, and even at midday you need the lights on.
Callum: Yes, I felt the same. People complain that it's ugly, but I don't agree with that at all. I rather like the brickwork.
Dr Ferris: So your brief is to turn it into something useful for students. What did you decide on?
Callum: Well, at first we thought of a café, but there are already three on campus. Then Priya suggested a sports hall, but the ceilings are too low. So in the end we've gone for a centre where students can work together on projects. You know, with workshops and meeting rooms.
Dr Ferris: And what evidence do you have that students want that?
Priya: We did a survey. We asked a hundred and fifty students, and the thing they said they were most short of was space for group work. We'd assumed they'd ask for more computers, but hardly anyone did, because they all bring their own laptops.
Dr Ferris: Good, that's precisely the sort of evidence I want to see in the report. Now, let's talk about the design itself. How will you deal with the light?
Callum: We considered making the windows larger, but the building's protected, so we're not permitted to change the front. Our solution is to open up the roof in the middle, and put in a glass one, so that the light comes down through all the floors.
Dr Ferris: It's a good idea, but have you thought about the disadvantages?
Priya: The cost, you mean?
Dr Ferris: Cost is one thing, but I was thinking of the temperature. A glass roof can turn a building into an oven in July. You'd need to show me how you'd keep it cool.
Callum: Could we use blinds?
Dr Ferris: You could, but it's better to stop the heat before it gets in. Have a look at the science museum in the town. They've used a special coating on the glass. I'd also like you to think about openings at the top, so that the hot air can escape. Those are the two things I'd concentrate on.
Priya: OK, coating and openings. I'll write that down.
Dr Ferris: And what about materials?
Callum: We want to reuse as much as possible. The old wooden shelves are oak, and they're beautiful. We're going to make them into tables.
Dr Ferris: Excellent. I like that very much.
Priya: And for the inside walls we're planning to use panels made of cork. It's light, and it absorbs sound, so people in the next room won't be disturbed.
Dr Ferris: Yes, noise is going to be a real issue in a building like that. Now, how are you going to present all this? Remember that the final presentation is in front of a panel, and two of them aren't architects.
Callum: We've started on some computer images.
Dr Ferris: Those are fine, but in my experience, people who aren't used to reading drawings respond much better to a physical model. They can walk round it. It doesn't have to be large.
Priya: I'd enjoy making that. I could do it in card.
Dr Ferris: Good. And keep the text on your slides to a minimum. Now, let's go through the timetable. What have you still got to do?
Callum: The floor plans need to be finished. I've promised to do those by Monday.
Dr Ferris: Right. Then once you've got the plans, you need to work out a budget. It needn't be exact, but the panel will definitely ask. There's a price guide in the department office that you can borrow.
Priya: And after that we should write the report, I suppose.
Dr Ferris: Yes, three thousand words, and please include the results of your survey as an appendix. They shouldn't be in the main text. Then leave yourselves at least two days for a rehearsal. Ask some friends to listen to you, preferably ones who know nothing about buildings.
Callum: My flatmates will be delighted.
Dr Ferris: I'm sure. Well, you've made a very promising start. Send me the first draft by the end of the month, and we'll meet again after that."""

S4 = """Good morning, everyone. In this series of lectures we've been looking at inventions that changed daily life without attracting much attention, and today I'd like to turn to one that is humming away quietly in almost every kitchen: the refrigerator. I'll talk about how people kept food cold before it existed, how artificial cooling was developed, and what effects it's had, both good and bad.

Let's begin with the period before machines. People have always known that food lasts longer when it's cold, and wherever there was winter ice, they found ways of keeping it. In Persia, more than two thousand years ago, engineers built large, cone-shaped buildings in the desert, in which ice could be stored right through the summer. The walls were extremely thick, and they were made of a special mixture containing sand, clay, and even goat hair, which kept the heat out.

In the nineteenth century, ice became an international business. A merchant from Boston called Frederic Tudor had the idea of cutting ice from frozen lakes in New England and shipping it to hot countries. When he started, in eighteen hundred and six, people laughed at him, and his first cargo, which went to the Caribbean, lost him a great deal of money. But he didn't give up. He discovered that if the blocks were packed in sawdust, which was a waste product that the timber mills were happy to give away, far less of the ice melted. By the eighteen thirties, he was sending ice as far as India, on a voyage which took four months.

Natural ice had its problems, however. A warm winter could ruin the trade, and as the cities grew, many of the lakes and rivers became polluted, so the ice was no longer safe to put in drinks. This encouraged inventors to look for an artificial method. The principle had been understood for some time. When a liquid evaporates, that is to say, turns into a gas, it takes in heat from its surroundings. You can feel this for yourself when you step out of a swimming pool and the water dries on your skin. A refrigerator simply repeats this process again and again, turning a liquid into a gas inside the cabinet, and then back into a liquid outside it.

The first industries to make use of the new machines were not, as you might expect, those that sold fresh fish or vegetables. It was the breweries that led the way, because beer has to be kept at a low temperature while it's being made, and until then it could only be produced in the cooler months. Meat companies soon followed, and in eighteen eighty-two a ship fitted with cooling equipment carried frozen lamb from New Zealand to London. It was still in perfect condition when it arrived, after more than three months at sea. This transformed the economy of New Zealand, which could now sell its meat on the other side of the world.

Refrigerators for the home came later. The early ones, which went on sale just before the First World War, cost more than a car, and they were noisy. More seriously, the gases inside them were poisonous, and there were several fatal accidents when they leaked. So in the late nineteen twenties, chemists developed a new group of gases, known as CFCs, which were neither poisonous nor likely to catch fire. They seemed to be the perfect answer, and sales of refrigerators rose rapidly. It was only in the nineteen seventies that scientists realised that these same gases were damaging the ozone layer, high up in the atmosphere, which protects us from the sun's radiation. They were eventually banned under an international agreement, which was signed in Montreal in nineteen eighty-seven, and which is often described as the most successful environmental treaty ever made.

So what has the refrigerator done for us? The benefits to health have been enormous. People could eat fresh fruit, milk and fish throughout the year, instead of food that had been preserved with salt, and doctors believe that this is one reason why cases of stomach cancer fell so sharply during the twentieth century. Refrigeration also allows hospitals to store blood and vaccines.

It's changed our habits, too. Before the fridge, most people went shopping every day. Afterwards, they could go once a week, and that, together with the car, encouraged the growth of large supermarkets on the edge of towns.

But there's another side to the story. You'd think that a machine that preserves food would reduce waste. In fact, in wealthy countries, households throw away a great deal of what they buy, partly because a large fridge encourages us to buy more than we need, and then to forget about it. And cooling requires energy. It's been estimated that refrigeration and air conditioning together use around a fifth of the world's electricity, and demand is growing fast.

Next week, we'll look at some new technologies which may help to solve that problem, including fridges that use magnets instead of gases. Thank you."""

TEAMS = [("A", "It is recommended for people with no previous experience."), ("B", "The working day ends very late."), ("C", "Workers need good local knowledge."),
         ("D", "The shifts are shorter than in other teams."), ("E", "It is physically demanding."), ("F", "Technical training is provided."), ("G", "An official check is required.")]

PARTS = [
    {"title": "Section 1: Booking a house move", "title_mn": "1-р хэсэг: Гэр нүүлгэх үйлчилгээ захиалах", "minutes": 8, "transcript": S1,
     "voices": {"Agent": "en-GB-Chirp3-HD-Leda", "Customer": "en-GB-Chirp3-HD-Charon"},
     "instructions": "Questions 1-10: Complete the booking form. Write ONE WORD AND/OR A NUMBER for each answer.",
     "instructions_mn": "1-10: Захиалгын маягтыг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ба/эсвэл ТОО бичнэ.",
     "questions": [
         gap(0, "Customer: Robert ______", ["pemberton"], "He spells it: P-E-M-B-E-R-T-O-N."),
         gap(0, "Moving from: 17 ______ Street", ["marlow"], "Seventeen, Marlow Street."),
         gap(0, "Problem with the building: the ______ is not working", ["lift", "elevator"], "It has been out of order and is closed off, so three men are needed."),
         gap(0, "Date of move: ______ March", ["18", "18th", "eighteenth", "the eighteenth"], "Not the twelfth: that is the day they get the keys."),
         gap(0, "Item needing special equipment: a ______", ["piano"], "An upright piano, £60 extra."),
         gap(0, "Customer must get a parking ______ from the council", ["permit"], "It takes about five working days."),
         gap(0, "Company will pack only the ______", ["glasses"], "His wife's antique glasses. The family will pack the rest."),
         gap(0, "Number of free boxes: ______", ["25", "twenty-five", "twenty five"], "After that they cost two pounds each."),
         gap(0, "Total price: £______", ["580", "five hundred and eighty"], "Including the piano and the glasses. £100 is only the deposit."),
         gap(0, "Customer heard about the company from a ______", ["neighbour", "neighbor"], "The company moved the neighbour's daughter."),
     ]},
    {"title": "Section 2: Festival volunteers' meeting", "title_mn": "2-р хэсэг: Наадмын сайн дурынхны уулзалт", "minutes": 8, "transcript": S2,
     "voices": {"Coordinator": "en-AU-Chirp3-HD-Aoede"},
     "instructions": "Questions 11-14: Choose the correct letter, A, B or C.  Questions 15-20: What does the speaker say about each volunteer team? Choose the correct letter, A-G (one letter is not needed).",
     "instructions_mn": "11-14: Зөв үсгийг (A, B эсвэл C) сонгоно уу.  15-20: Илтгэгч баг бүрийн талаар юу хэлж байна вэ? Зөв үсгийг (A-G) сонгоно уу. Нэг үсэг илүү.",
     "questions": [
         mcq(0, "Who started the Riverside Festival?", [("A", "the town council"), ("B", "a tourist organisation"), ("C", "a group of musicians")], "C", "Local musicians who had nowhere to perform. The council joined ten years later."),
         mcq(0, "What is new at the festival this year?", [("A", "the cups used for drinks"), ("B", "the position of the stages"), ("C", "the price of tickets")], "A", "Reusable cups with a one-pound deposit. The stages and prices are unchanged."),
         mcq(0, "What will volunteers receive if they work three shifts?", [("A", "a small payment"), ("B", "a pass for the whole weekend"), ("C", "tickets for their family")], "B", "There is no pay and no tickets for friends or family."),
         mcq(0, "What does the speaker say about the training?", [("A", "It lasts a full day."), ("B", "Volunteers must attend both sessions."), ("C", "It is mainly about emergencies.")], "C", "It has been cut to two hours, and one session is enough."),
         ending(0, "Information tent", TEAMS, "C", "For people who know the town well."),
         ending(0, "Car park", TEAMS, "E", "Outdoors and standing for the entire shift."),
         ending(0, "Children's area", TEAMS, "G", "A background check is required by law."),
         ending(0, "Stage crew", TEAMS, "B", "Often still working at one in the morning. No technical knowledge is needed."),
         ending(0, "Recycling team", TEAMS, "A", "New volunteers are paired with experienced ones."),
         ending(0, "Ticket gate", TEAMS, "D", "Three hours instead of five."),
     ]},
    {"title": "Section 3: Building design project", "title_mn": "3-р хэсэг: Барилгын зураг төслийн хэлэлцүүлэг", "minutes": 7, "transcript": S3,
     "voices": {"Dr Ferris": "en-GB-Chirp3-HD-Orus", "Priya": "en-GB-Chirp3-HD-Zephyr", "Callum": "en-AU-Chirp3-HD-Puck"},
     "instructions": "Questions 21-26: Choose the correct letter, A, B or C.  Questions 27-30: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "21-26: Зөв үсгийг (A, B эсвэл C) сонгоно уу.  27-30: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         mcq(0, "What did both students notice about the old library?", [("A", "It was in poor condition."), ("B", "It had very little natural light."), ("C", "It was unattractive.")], "B", "The windows are tiny. The structure is good, and Callum likes the brickwork."),
         mcq(0, "Why did the students reject the idea of a sports hall?", [("A", "The ceilings are not high enough."), ("B", "There are already several on campus."), ("C", "It would cost too much.")], "A", "There are already three cafés, not sports halls."),
         mcq(0, "What did the survey show that students need most?", [("A", "more computers"), ("B", "quieter study areas"), ("C", "places to work in groups")], "C", "Hardly anyone asked for computers."),
         mcq(0, "Why can't the students make the windows larger?", [("A", "It would weaken the walls."), ("B", "The building is protected."), ("C", "The rooms would become too hot.")], "B", "They are not permitted to change the front."),
         mcq(0, "What does Dr Ferris say about using blinds?", [("A", "They would make the building dark."), ("B", "It is better to stop the heat earlier."), ("C", "They would cost too much.")], "B", "You could use them, but it is better to stop the heat before it gets in."),
         mcq(0, "Why does Dr Ferris mention the science museum?", [("A", "Its glass has a special coating."), ("B", "Its roof was replaced recently."), ("C", "It is popular with students.")], "A", "The coating keeps the heat out. He also recommends openings at the top."),
         gap(0, "The old wooden shelves will be made into ______.", ["tables"], "They are oak."),
         gap(0, "Panels made of ______ will reduce noise between rooms.", ["cork"], "It is light and absorbs sound."),
         gap(0, "The panel will understand the design better if they see a physical ______.", ["model"], "Two members of the panel are not architects."),
         gap(0, "The survey results should go in an ______ to the report.", ["appendix"], "Not in the main text."),
     ]},
    {"title": "Section 4: Lecture on the history of refrigeration", "title_mn": "4-р хэсэг: Хөргөлтийн түүхийн тухай лекц", "minutes": 7, "transcript": S4,
     "voices": {"Lecturer": "en-GB-Chirp3-HD-Kore"},
     "instructions": "Questions 31-40: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "31-40: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         gap(0, "In ancient Persia, ice was kept in buildings with thick walls made of sand, clay and goat ______.", ["hair"], "The mixture kept the heat out."),
         gap(0, "Frederic Tudor reduced melting by packing ice in ______.", ["sawdust"], "A waste product from timber mills."),
         gap(0, "Natural ice became unsafe because many lakes and rivers were ______.", ["polluted"], "This happened as the cities grew."),
         gap(0, "Cooling works because a liquid takes in ______ when it evaporates.", ["heat"], "From its surroundings."),
         gap(0, "The first industry to use cooling machines produced ______.", ["beer"], "The breweries led the way."),
         gap(0, "In 1882, a refrigerated ship carried ______ from New Zealand to London.", ["lamb", "meat"], "It arrived in perfect condition after more than three months."),
         gap(0, "The gases in early home refrigerators were ______.", ["poisonous", "toxic"], "There were fatal accidents when they leaked."),
         gap(0, "CFC gases were later found to damage the ______ layer.", ["ozone"], "They were banned after the Montreal agreement of 1987."),
         gap(0, "People no longer had to eat so much food preserved with ______.", ["salt"], "One possible reason for fewer cases of stomach cancer."),
         gap(0, "Large refrigerators may increase food ______ in wealthy countries.", ["waste"], "People buy more than they need and forget about it."),
     ]},
]
