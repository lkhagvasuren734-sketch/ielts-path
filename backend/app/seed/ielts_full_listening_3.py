"""Full-length Listening, set 3 (original script, ~3,000 words, 40 questions).

Voices: S1 Clerk (female) + Passenger (male); S2 Manager (male, British); S3 Priya (female), Jack (male), Dr Hale (female, Australian);
S4 Lecturer (female, British)."""
from app.seed.ielts_full_reading import ending
from app.seed.ielts_tests_data import gap, mcq, multi

N = 3

S1 = """Clerk: Good morning, Northgate Station lost property. How can I help?
Passenger: Hello, I think I left a bag on a train yesterday evening, and I'm hoping somebody has handed it in.
Clerk: I'm sorry to hear that. Let's see if we can find it. Can I take some details? What's your name?
Passenger: It's Martin Delaney. Delaney is D, E, L, A, N, E, Y.
Clerk: Thank you, Mr Delaney. And which train were you travelling on?
Passenger: It was the six forty-five from Manchester to Leeds. I got on at Piccadilly, and I got off here at Northgate at about seven forty.
Clerk: Six forty-five, that's usually a very busy service. Do you remember which coach you were sitting in?
Passenger: I think it was coach C, near the middle of the train. I had a seat by the window, and I remember putting the bag on the rack above my head.
Clerk: Right, I'll note that down. Now, what kind of bag was it?
Passenger: It's a rucksack, not a suitcase. It's navy blue, but it has a bright orange stripe down the front, so it's quite easy to recognise.
Clerk: And is there a brand name on it?
Passenger: Yes, it's a Trekmaster. I got it as a birthday present last year.
Clerk: Good. Can you tell me what was inside it? That helps us to identify it, and of course to check it's yours.
Passenger: Well, there was a laptop in a grey case, and a pair of walking boots, which were wrapped in a plastic bag because they were muddy. And, er, a paperback book, a thriller I was reading on the journey.
Clerk: And was there anything valuable, such as keys or a wallet?
Passenger: Fortunately not. My wallet was in my jacket. The laptop is the main problem, because it has all my work on it.
Clerk: I understand. Let me check what we have on the system. We've had about thirty items handed in since yesterday evening. Can you hold on for a minute?
Passenger: Of course.
Clerk: Hmm, I can see a black rucksack, a green umbrella, and a blue bag with an orange stripe. That could be yours. It was handed in by a member of the cleaning staff at eight fifteen last night.
Passenger: That sounds like mine. Oh, what a relief!
Clerk: It was found on the train when it arrived at the depot, so it must have been left behind. It's been sent to our main office, which is at the Central Station in Leeds, rather than here.
Passenger: Oh, I see. Is that far from here?
Clerk: It's about ten minutes by train. You can collect it any weekday between nine and five. The office is closed at the weekend.
Passenger: I could go tomorrow, then. Is there a charge?
Clerk: There's a handling fee of five pounds for each item, but it's free for children's items. You'll need to bring some photo identification, such as a passport or a driving licence.
Passenger: That's no problem. Could I ask a friend to collect it for me instead? I'm working in a different town tomorrow.
Clerk: Yes, as long as your friend brings a letter from you, signed, and a photocopy of your passport. Otherwise, we can't release it.
Passenger: Okay, I'll think about it. I'd rather go myself, to be honest, in case there's a problem with the laptop.
Clerk: If you like, I can have it sent to this station, which takes two days, and costs a little more. Then you can collect it from here.
Passenger: No, that's too long. I'll go to Leeds. What's the address of the office, please?
Clerk: It's on Platform Nine, right at the end, next to the cafe. Look for the blue sign.
Passenger: Thank you. And do you have a reference number that I can quote?
Clerk: Yes, it's L, one, seven, four, eight. I'll also give you a telephone number in case you have any problems. It's oh one one three, four nine six, oh seven two two.
Passenger: Let me repeat that. Oh one one three, four nine six, oh seven two two. Is that right?
Clerk: That's right. Now, is there anything else I can help you with?
Passenger: No, that's everything. You've been very helpful. Thank you so much.
Clerk: You're welcome, Mr Delaney. I hope you get your laptop back safely. Goodbye."""

S2 = """Good evening, everybody, and thank you for coming to this welcome session at the Eastfield Sports Centre. My name is Paul, and I'm the manager here. I'd like to tell you what's available for new members, explain how the membership system works, and then answer any questions. I'll try to keep it short, because I know many of you would like to see the pool.

First of all, the centre. It opened in two thousand and four, and it's owned by the council, although it's run by a charity. That means any profit we make goes back into the centre, and we're able to keep our prices lower than most private gyms. We've got three main areas: a swimming pool, a gym, and a sports hall for activities such as badminton and basketball. Next year, we're going to build a climbing wall, which has been the most requested new feature in our member surveys.

Now, the membership. There are three types. The standard membership costs thirty-two pounds a month and lets you use the gym and the pool at any time. The off-peak membership costs only twenty-two pounds, but you can only visit before four in the afternoon on weekdays. That's the cheapest option, and it's popular with retired people and shift workers. Finally, there's the family membership, which covers two adults and up to three children. Until recently, there was a joining fee for each of these, but we've decided to remove it, so you only pay the monthly amount. You can also cancel at any time, with a month's notice. There's no minimum contract.

I'd like to say a few words about the gym, because that's where most people go. It's open from six in the morning until ten at night. Everyone who joins is offered a free induction, which lasts forty-five minutes, with one of our instructors. They'll show you how to use the machines, and they'll write a programme for you, depending on your goals. If you want to lose weight or build strength, they'll suggest different exercises. The induction is free, but you do have to book, so please speak to somebody at the front desk on your way out.

Now, the classes. We run over thirty classes every week, and they're all included in the membership. Let me go through some of the most popular. On Monday evenings, there's a yoga class, which is aimed at beginners. It's very relaxing, and it's particularly good for people who work at a desk all day. On Tuesday mornings, we offer an aqua-fit class in the pool, which is low impact, so it's suitable for people with joint problems. Wednesdays are for spinning, which is cycling on stationary bikes, and I should warn you that it's quite demanding, and the music's rather loud. On Thursday, there's a lunchtime boxing fitness class, which doesn't involve any contact, so you won't get hit. And on Friday evening, we have a dance session, which is great fun, but you need to book, because it fills up quickly. Finally, on Saturday mornings there's a children's swimming lesson, and that's the only class which isn't free. It costs four pounds a session.

A few practical details. The car park is free for the first two hours, but you'll need to register your car number at the desk. If you're cycling here, which I encourage, there's a secure shelter behind the building, and you can borrow a lock from reception. The café is on the first floor, and it overlooks the pool, so parents can watch their children swimming. It's open until eight in the evening, and it serves hot meals as well as drinks and snacks.

Let me also mention the changing rooms. We've just renovated them, and they now have bigger lockers. You need a one-pound coin for them, which you get back when you open the locker. If you don't have change, there's a machine in the entrance. Please remember to take your belongings with you at the end of each session, because we empty the lockers every night, and anything left behind is taken to the lost property box at the desk.

Finally, our safety rules. Children under eight must be accompanied by an adult in the pool at all times. Please shower before you swim. And please don't run on the poolside, however tempting it is, because the floor is very slippery.

Right, that's all from me. If you'd like to join this evening, we have a special offer: if you sign up today, you'll get the first month for half price. Ask one of the staff at the table by the door, and they'll tell you how to do it. Now, are there any questions?"""

S3 = """Dr Hale: Thank you for coming, Priya and Jack. I've read your draft report on the river survey, and I'd like to talk through it with you. First, what did you think of the fieldwork itself?
Priya: Honestly, it was harder than I expected. We had to walk about four kilometres along the river, taking samples at six different points, and it rained for most of the day.
Jack: The weather wasn't the worst problem. For me, it was the equipment. The water-testing kit was complicated, and at the first two sites we weren't sure we were using it correctly.
Dr Hale: That's very common. How did you solve it?
Jack: We stopped and read the instructions again, then we compared our results with another group's. After that it went more smoothly.
Dr Hale: Good. Now, your results. You found that the level of nitrates was highest at the fourth site. Why do you think that was?
Priya: Our first idea was that there was a factory nearby, but when we looked at the map, we saw it was actually a farm that uses fertiliser. The field runs right down to the bank.
Jack: We also noticed a drain pipe at that point, which could carry the water from the field straight into the river after rain.
Dr Hale: That's a sensible explanation. But in your draft, you say that the farm is definitely responsible. I'd be a little more careful. You only took one sample at each site, so you can't be sure.
Priya: You're right. We'll change it to say that the farm is the most likely cause, and that more samples would be needed to confirm it.
Dr Hale: Good. Now, the graphs. I noticed that you've used a pie chart for the nitrate levels at the six sites. Is that the best choice?
Jack: Priya wanted a pie chart because it looks colourful, but I thought a bar chart would be clearer.
Priya: Well, I've changed my mind. If you want to compare six sites, a bar chart makes it easier to see which is highest.
Dr Hale: Exactly. Pie charts are really for showing parts of a whole. Switch to a bar chart, and put the sites in the order they appear along the river, so that readers can see how the level changes as the river flows downstream.
Jack: That's a good point. We hadn't thought of that.
Dr Hale: Next, the section on the background. It's rather long, about fifteen hundred words, and the examiners will want you to focus on your own results. Which sources did you use?
Priya: Mostly textbooks and a couple of government websites. We found one useful article, but it's more than twenty years old.
Dr Hale: Try to find something more recent. The library has an online database of journals, and you can search it for articles on river pollution published in the last five years. If you need help, one of the librarians will show you how.
Jack: We didn't know we could do that. We'll go tomorrow.
Dr Hale: Now, let me turn to the conclusion, which is rather brief. You should say what the results mean for the local area. For instance, is the water safe for the wildlife, and is there anything the council could do?
Priya: We thought about suggesting a strip of grass or trees between the field and the river, which would absorb some of the fertiliser before it reaches the water.
Dr Hale: Yes, that's called a buffer strip, and it's widely recommended. Include that, and describe it briefly.
Jack: Should we also say something about the limitations of our study?
Dr Hale: Definitely. Mention that you only surveyed on one day, that you took only one sample per site, and that the weather may have affected the results, since heavy rain can dilute pollution or wash more of it into the river.
Priya: So we should say that the rain could have worked in either direction.
Dr Hale: Precisely. Now, what's your timetable? The deadline is the twelfth of December.
Jack: We're planning to finish the new graphs by the end of this week, then rewrite the background section, and then the conclusion. That leaves us a week to check everything.
Dr Hale: That seems realistic. I'd also suggest you ask somebody outside the group to read it through, to check the language and the layout.
Priya: Okay. Thank you, Dr Hale, that's very helpful.
Dr Hale: You're welcome. Send me the revised version by the fifth, and I'll give you brief comments before you submit."""

S4 = """Good morning. In today's lecture I want to look at a form of renewable energy that has attracted a great deal of interest over the last twenty years, but which is still much less developed than wind or solar power: energy from the sea. I'll talk about the two main types, waves and tides, and then say something about the difficulties facing the industry.

Let me begin with some background. The oceans cover about seventy per cent of the Earth's surface, and the energy they contain is enormous. Scientists estimate that, if we could capture even a small fraction of the power of waves, it would be enough to supply a large proportion of the world's electricity. The problem, of course, is capturing it in a way that is both efficient and affordable.

Tidal power is the older and better-established technology. The tides are caused by the gravitational pull of the Moon, and to a lesser extent the Sun, and they are completely predictable. We can say with confidence where the water level will be at any time, in any year, and that is a big advantage over wind and solar, which depend on the weather. The first large tidal power station was built at La Rance, in northern France, in nineteen sixty-six. It uses a barrage, which is a kind of dam built across a river mouth. As the tide comes in, the water flows through turbines, and when it goes out, it flows back through them in the opposite direction, so electricity is produced twice a day. La Rance is still working, and it generates enough power for about two hundred thousand homes.

However, barrages have a considerable disadvantage. They change the flow of the water and can damage the habitats of fish and birds living in the estuary, and for that reason few new ones have been built. A more recent idea is the tidal stream turbine, which looks rather like an underwater wind turbine. These are placed on the seabed in places where the currents are strong, and they have much less environmental impact. The largest project of this kind is in Scotland, where a group of turbines in the Pentland Firth began supplying electricity to the national grid in two thousand and sixteen.

Now, turning to wave power. Waves are produced by the wind blowing across the surface of the sea, and their energy is much more concentrated than that of the wind itself. The best locations are on the western coasts of continents, where the wind has travelled a long distance across open water; Scotland, Ireland and Portugal, for example. A wide variety of devices have been tested. Some float on the surface and move up and down with the waves, using the motion to drive a pump. Others are fixed to the shore, and trap the air in a chamber; the waves force the air in and out, and it spins a turbine. One of the earliest, built on the Scottish island of Islay in two thousand, worked this way.

So why aren't we all using wave power? There are three main reasons. First, the sea is an extremely hostile environment. Storms can generate waves of more than twenty metres, which destroy devices that aren't strong enough, but if you make them strong enough to survive, they become too expensive. Several companies have gone bankrupt because their prototypes were wrecked in the first winter. Second, salt water causes corrosion, and marine growth, such as barnacles, builds up on the machinery and reduces its efficiency, so regular maintenance is necessary. And maintenance at sea is difficult and costly, because the boats can only reach the devices when the weather is calm.

The third problem is that the electricity has to be transported back to land, and this requires long underwater cables, which are very expensive, particularly if the wave farm is far from the coast. Because of all of these factors, the cost of electricity from waves is currently several times higher than that from wind turbines.

Nevertheless, there are reasons for optimism. Costs are falling as the technology matures, and governments in several countries have offered financial support to projects. Some engineers suggest combining wave devices with offshore wind farms, so that they share the same cables and maintenance crews. And in places which are isolated, such as small islands, which presently rely on imported diesel for their electricity, even expensive wave power could be an attractive alternative.

To sum up, marine energy is not going to solve the world's energy problem on its own, but it can make a useful contribution, especially in coastal regions. For next week's seminar, please read the two articles on the course website, and prepare a short summary of the environmental effects of tidal barrages."""

DAYS = [("A", "Monday"), ("B", "Tuesday"), ("C", "Wednesday"), ("D", "Thursday"), ("E", "Friday"), ("F", "Saturday"), ("G", "Sunday")]
OPT5 = lambda *t: list(zip("ABCDE", t))

PARTS = [
    {"title": "Section 1: Lost property enquiry", "title_mn": "1-р хэсэг: Гээгдсэн эд зүйлийн лавлагаа", "minutes": 8, "transcript": S1,
     "voices": {"Clerk": "en-GB-Chirp3-HD-Kore", "Passenger": "en-GB-Chirp3-HD-Puck"},
     "instructions": "Questions 1-10: Complete the lost property form. Write ONE WORD AND/OR A NUMBER for each answer.",
     "instructions_mn": "1-10: Гээгдсэн эд зүйлийн маягтыг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ба/эсвэл ТОО бичнэ.",
     "questions": [
         gap(0, "Surname: ______", ["delaney"], "Spelled out."),
         gap(0, "Train: the ______ from Manchester to Leeds", ["6.45", "6:45", "18.45", "six forty-five", "six forty five", "645"], "Evening service."),
         gap(0, "Seat in coach ______", ["c"], "Near the middle of the train."),
         gap(0, "Item: a ______ (not a suitcase)", ["rucksack", "backpack"], "Not a suitcase."),
         gap(0, "Colour: navy blue with an ______ stripe", ["orange"], "Down the front."),
         gap(0, "Brand: ______", ["trekmaster"], "A birthday present."),
         gap(0, "Contents: laptop, walking boots and a ______", ["book", "paperback", "thriller"], "Read on the journey."),
         gap(0, "Collect from the main office in ______ (weekdays only)", ["leeds"], "Central Station."),
         gap(0, "Fee: £______ per item", ["5", "five"], "Free for children's items."),
         gap(0, "Reference number: L ______", ["1748"], "Read out digit by digit."),
     ]},
    {"title": "Section 2: Sports centre welcome talk", "title_mn": "2-р хэсэг: Спорт төвийн хүлээн авалтын яриа", "minutes": 8, "transcript": S2,
     "voices": {"Manager": "en-GB-Chirp3-HD-Orus"},
     "instructions": "Questions 11-14: Choose TWO letters, A-E for each pair.  Questions 15-20: Which day is each class held? Choose the correct letter, A-G.",
     "instructions_mn": "11-14: Хос тус бүрээс хоёр үсгийг (A-E) сонгоно уу.  15-20: Анги бүр аль өдөр болдог вэ? Зөв үсгийг (A-G) сонгоно уу.",
     "questions": [
         *multi(0, "n6", "Which TWO things does the manager say about the centre?",
                OPT5("It is owned by a private company.", "Profits are used to improve the centre.", "It opened in 2004.", "It has a climbing wall.", "It is open all night."), "BC",
                "Run by a charity; opened in 2004; the climbing wall is only planned."),
         *multi(0, "n7", "Which TWO changes to the membership system are mentioned?",
                OPT5("The joining fee has been removed.", "Members must sign a one-year contract.", "Members can cancel with a month's notice.", "Family membership now covers five people.", "Off-peak membership is more expensive."), "AC",
                "No joining fee; cancel with a month's notice, no minimum contract."),
         ending(0, "Beginners' yoga", DAYS, "A", "Monday evenings."),
         ending(0, "Aqua-fit", DAYS, "B", "Tuesday mornings."),
         ending(0, "Spinning", DAYS, "C", "Wednesdays."),
         ending(0, "Boxing fitness", DAYS, "D", "Thursday lunchtime."),
         ending(0, "Dance session", DAYS, "E", "Friday evening; booking needed."),
         ending(0, "Children's swimming lesson", DAYS, "F", "Saturday morning; the only paid class."),
     ]},
    {"title": "Section 3: River survey report discussion", "title_mn": "3-р хэсэг: Голын судалгааны тайлангийн хэлэлцүүлэг", "minutes": 7, "transcript": S3,
     "voices": {"Dr Hale": "en-AU-Chirp3-HD-Leda", "Priya": "en-GB-Chirp3-HD-Zephyr", "Jack": "en-GB-Chirp3-HD-Fenrir"},
     "instructions": "Questions 21-25: Choose the correct letter, A, B or C.  Questions 26-30: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "21-25: Зөв үсгийг сонгоно уу.  26-30: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         mcq(0, "What did Jack find most difficult about the fieldwork?", [("A", "the long walk"), ("B", "the rain"), ("C", "the testing equipment")], "C", "Not sure how to use the kit at first."),
         mcq(0, "The highest nitrate level was found near", [("A", "a factory"), ("B", "a farm"), ("C", "a town")], "B", "A farm using fertiliser."),
         mcq(0, "Dr Hale advises the students to", [("A", "describe the farm as the most likely cause"), ("B", "remove the nitrate results"), ("C", "take more samples on the same day")], "A", "Be more careful about claiming certainty."),
         mcq(0, "Dr Hale says pie charts are suitable for", [("A", "comparing sites"), ("B", "showing parts of a whole"), ("C", "showing change over time")], "B", "Switch to a bar chart for comparison."),
         mcq(0, "What does Dr Hale suggest about the background section?", [("A", "Make it longer"), ("B", "Include more recent sources"), ("C", "Use only textbooks")], "B", "Find articles from the last five years."),
         gap(0, "A strip of grass between the field and the river is called a ______ strip.", ["buffer"], "Absorbs fertiliser."),
         gap(0, "They surveyed on only one ______, so conditions may not be typical.", ["day"], "A limitation."),
         gap(0, "Heavy rain can ______ pollution or carry more of it into the river.", ["dilute"], "It could work in either direction."),
         gap(0, "The deadline for the report is the ______ of December.", ["twelfth", "12th", "12"], "Twelfth."),
         gap(0, "The students should ask someone ______ the group to read the report.", ["outside"], "To check language and layout."),
     ]},
    {"title": "Section 4: Lecture on marine energy", "title_mn": "4-р хэсэг: Далайн эрчим хүчний тухай лекц", "minutes": 7, "transcript": S4,
     "voices": {"Lecturer": "en-GB-Chirp3-HD-Aoede"},
     "instructions": "Questions 31-40: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "31-40: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         gap(0, "The oceans cover about ______ per cent of the Earth's surface.", ["70", "seventy"], "Background."),
         gap(0, "Tides are caused mainly by the gravitational pull of the ______.", ["moon"], "And to a lesser extent the Sun."),
         gap(0, "An advantage of tidal power is that it is completely ______.", ["predictable"], "Unlike wind and solar."),
         gap(0, "La Rance is a ______ built across a river mouth.", ["barrage"], "Built in 1966."),
         gap(0, "Barrages can damage the ______ of fish and birds.", ["habitats", "habitat"], "In the estuary."),
         gap(0, "Tidal stream turbines are placed on the ______.", ["seabed", "sea bed"], "Where currents are strong."),
         gap(0, "The best places for waves are on the ______ coasts of continents.", ["western", "west"], "The wind has travelled far."),
         gap(0, "Waves of over twenty metres can destroy devices during ______.", ["storms", "storm"], "Devices must be strong."),
         gap(0, "Salt water causes ______.", ["corrosion"], "Maintenance is needed."),
         gap(0, "Wave energy could be useful on small ______ that rely on imported diesel.", ["islands", "island"], "Remote areas."),
     ]},
]
