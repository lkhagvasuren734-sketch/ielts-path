"""Full-length Listening, set 6 (original script, ~3,000 words, 40 questions).

Voices: S1 Receptionist (female) + Customer (female); S2 Farmer (male, Australian); S3 Dr Weiss (female, British), Oliver (male), Zara (female);
S4 Lecturer (male, British)."""
from app.seed.ielts_full_reading import ending
from app.seed.ielts_tests_data import gap, mcq, multi

N = 6

S1 = """Receptionist: Good afternoon, HomeFix Repairs. Can I help you?
Customer: Yes, hello. My washing machine has stopped working, and I'd like somebody to come and repair it as soon as possible.
Receptionist: I'm sorry to hear that. I'll take some details and see when an engineer can visit. Can I have your name, please?
Customer: It's Grace Mbeki. That's M, B, E, K, I.
Receptionist: Thank you, Ms Mbeki. And your address?
Customer: Flat six, Cedar Court, which is on Linden Avenue. The postcode is N, W, three, seven, R, T.
Receptionist: N, W, three, seven, R, T. Lovely. Now, tell me about the machine. What make is it?
Customer: It's a Bosch, I think. Let me look. Yes, it's a Bosch, and it's a front loader. I bought it about six years ago.
Receptionist: That's useful. And what exactly is the problem?
Customer: Well, it started making a terrible grinding noise during the spin cycle, and then it stopped halfway through the wash. Now when I press the button nothing happens at all. There's just a red light flashing.
Receptionist: Is there any water left in the drum?
Customer: Yes, it's full of water, and my clothes are inside, which is rather inconvenient.
Receptionist: I can imagine. Before we arrange a visit, there's one thing you should try. Please check that the plug is properly in the socket, and that the fuse in the plug hasn't blown.
Customer: I've already done that. I even tried it in another socket, and it made no difference.
Receptionist: In that case, I think it's probably a fault with the pump, or the motor. It's best to have an engineer look at it. When would suit you?
Customer: I work from home, so I'm free most days, except on Thursday, when I have to go to the dentist in the morning.
Receptionist: Our next available appointment is on Wednesday, and then there's one on Friday. The engineers come either in the morning, between eight and twelve, or in the afternoon, between twelve and four.
Customer: Wednesday would be best. And I'd prefer the afternoon, because I have an online meeting in the morning.
Receptionist: Wednesday afternoon, then. I'll put you down for that. The engineer's name is Karim, and he'll call you about thirty minutes before he arrives.
Customer: That's very helpful. What will it cost? I'm worried it might be more than the machine is worth.
Receptionist: There's a call-out charge of forty pounds, which includes the first half hour of work. If the repair takes longer, there's an additional charge of twenty pounds for each extra half hour. Parts are charged separately, and the engineer will tell you the price before he starts, so you can decide whether you want to go ahead.
Customer: That sounds fair. If it turns out to be too expensive, do I still pay the forty pounds?
Receptionist: Yes, I'm afraid you do. That covers the diagnosis. But there's a discount if you decide to replace the machine through us. We sell reconditioned machines with a one-year guarantee.
Customer: I'll think about that if I need to. Do you have a guarantee on the repair itself?
Receptionist: Yes, all our repairs have a ninety-day guarantee on the parts and the labour.
Customer: Good. How do I pay? By card?
Receptionist: The engineer has a card machine, so you can pay on the day. We also take cash and cheques, but not credit cards from abroad.
Customer: A card will be fine. Now, is there anything I should do to prepare for the visit?
Receptionist: Yes, please try to empty the machine, if you can, and move it away from the wall, so that he can reach the back. Be careful, though, because it will be heavy with the water in it. If you can't, he'll do it himself, but it'll take extra time.
Customer: I'll ask my neighbour to help me. Oh, and one more thing. Is there a parking space for the van? I live in a flat, and the street is quite narrow.
Receptionist: He'll find somewhere. But if you have a visitor's permit, it would help to leave it at the front door.
Customer: I'll do that. I think that's everything. Could you send me an email to confirm?
Receptionist: Certainly. What's your email address?
Customer: It's grace dot mbeki at skymail dot com, with Mbeki spelled the way I told you.
Receptionist: Thank you, Ms Mbeki. You'll receive the confirmation in a few minutes, and a reminder the day before. Is there anything else?
Customer: No, that's all. Thank you very much.
Receptionist: Thank you for calling HomeFix. Goodbye."""

S2 = """Good morning, everyone. Please gather round, and mind the puddles, because it rained heavily last night. My name's Dave Collins, and welcome to Hillside Farm. I've been farming here for twenty-five years, as my father did before me, and I'm very pleased to have you with us today. Before we go and meet the animals, I'd like to explain a few things about the farm and about today's visit.

Hillside Farm is a family farm of about two hundred hectares, and we produce milk, eggs and wool. We have a hundred and twenty dairy cows, three hundred sheep and about four hundred hens. Until twelve years ago, we only kept cattle, but the price of milk fell so low that we had to find another way to make a living. So we began to diversify, and one of the best decisions was to open the farm to visitors. Now, around ten thousand people come each year, including a lot of school groups like yours.

Let me tell you about today's programme. First, we'll go to the milking parlour, where you can see how the cows are milked. We have a machine that does most of the work, but the cows are milked twice a day, at six in the morning and at four in the afternoon, so you will see it at four o'clock, as we'll be there. Please keep your voices low in the parlour, as loud noises make the cows nervous, and they give less milk.

Then we'll go to the barn, where the calves are kept. You'll be allowed to feed them, with a bottle, but please wash your hands both before and after, because calves can catch infections from people, and people can catch them from calves. That's very important, and there are sinks at the door. After that, we'll visit the sheep. This is the busiest time of year for them because it's lambing season, and you may be lucky enough to see a lamb being born. I can't promise, though, as nature doesn't work to a timetable.

After lunch, which you'll have in the large barn, we have a series of activities. There's a tractor ride around the fields, which lasts about twenty minutes. There's an egg-collecting trip to the hen house, where you can take home any eggs you find, so I'd advise you to bring a box or a bag. And finally, there's a short talk by my daughter Emily, who is a vet, about how we look after the health of the animals.

Now, some rules, which are for your own safety, so please listen carefully. First, never go into a field or an enclosure on your own, even if the gate is open. Some of our animals, especially the bull, can be dangerous. Second, don't feed any animals unless a member of staff has given you permission, because different animals need different food, and eating the wrong thing can make them ill. Third, keep away from the machinery. Fourth, there's a stream at the bottom of the farm, and it's deeper than it looks, so please don't go near it. And lastly, please close all the gates behind you. It's amazing how often a gate left open leads to a sheep in somebody's garden.

Let me say something about what we're doing for the environment, since I know that you've been studying it at school. We use solar panels on the barn roof, which provide most of our electricity. We collect rainwater from the roofs and use it to wash the milking equipment. And we have planted hedges around the fields, about four kilometres in total, which provide a habitat for birds and insects. The result is that we now have several species that had disappeared from the area. Farmers are often accused of damaging the countryside, and, in some cases, that's fair, but many of us are working hard to do things differently.

Does anyone have any questions before we start? Yes, the girl at the back? Is it true that cows have best friends? Well, scientists have found that cows do have preferences, and that they become stressed if they're separated from a particular companion. So I'd say yes. And you, in the blue jacket? How much milk does a cow give? On average, about twenty-five litres a day, which is enough to fill about fifty bottles. But the best cows can give forty.

Right, if there are no more questions, let's make a start. Teachers, could you please count your groups, so that nobody gets left behind? And please remember to put your boots on, because the path to the milking parlour is muddy. Follow me."""

S3 = """Dr Weiss: Hello, Oliver, hello, Zara. I've read your lab report on the plant growth experiment. Overall, it's a good piece of work, but I have some comments. Shall we go through the report together?
Oliver: Yes, please. We were a bit worried about the results, because they weren't what we expected.
Dr Weiss: Remind me what your hypothesis was.
Zara: We predicted that plants given a liquid fertiliser would grow taller than those without it, after four weeks. We planted forty bean seeds, twenty in each group, and measured them every week.
Dr Weiss: And what did you find?
Oliver: That was the surprise. By the end of the third week the fertilised plants were taller, but by the fourth week the unfertilised ones had caught up, and some were even taller.
Dr Weiss: Interesting. Do you have an explanation?
Zara: Our first thought was that we gave them too much fertiliser, which could have damaged the roots. Oliver thinks it might have been the light, since some of the pots were closer to the window.
Dr Weiss: Both explanations are plausible, and I'd like to see both of them in your discussion. But the second one is more worrying, from the point of view of your method. If the pots were not in comparable positions, then the experiment wasn't a fair test.
Oliver: We didn't think about that at the time. We just placed the pots on the shelf as there was space.
Dr Weiss: It's a common mistake. In future, you should rotate the pots regularly, or arrange them in random positions. Now, the method section. You describe the soil as 'ordinary garden soil'. That isn't precise enough.
Zara: We took it from the garden behind the laboratory. I suppose we should have used the same compost for all of the pots.
Dr Weiss: Exactly. If the soil is different, you can't be certain that the fertiliser caused the difference. Next, the results table. I noticed that you've given the heights to the nearest centimetre. Why?
Oliver: Because the ruler we used only had centimetre markings.
Dr Weiss: A ruler with millimetres would have been better for plants of this size. Small differences can make a large difference to your statistics. Still, you've presented the table clearly, and I like the graph.
Zara: We spent a long time on it. We drew a line for each group, with the average height each week.
Dr Weiss: That's the right approach. One thing is missing, though. You haven't added any measure of how much the plants varied within each group. If the heights in one group ranged from five to twenty centimetres, the average wouldn't tell you much.
Oliver: Would we need to calculate the standard deviation?
Dr Weiss: Yes, that would be the best way. If you find it too difficult, you could at least show the highest and lowest values. Do you know how to do it in the spreadsheet?
Zara: I think so. I've used the formula before. I'll ask a friend in the maths department if I get stuck.
Dr Weiss: Good. Now, the conclusion. You wrote that 'the fertiliser had no effect on growth'. I'd be more cautious. You only tested one type of fertiliser, at one concentration, in one species of plant, and your sample was small. A better conclusion would be that your experiment didn't show a clear effect, and that further research was needed.
Oliver: That makes sense. We shouldn't claim more than the data supports.
Dr Weiss: Precisely. One last thing, the references. You have only three, and two of them are websites. I'd like to see at least two articles from scientific journals.
Zara: Okay. Is it all right if we send you a revised version next week?
Dr Weiss: Yes, send it by next Friday, and I'll mark it as a second draft. Well done, both of you. It's an honest report, and that's what matters in science.
Oliver: Thank you, Dr Weiss.
Zara: Thanks very much."""

S4 = """Good afternoon, everyone. In this lecture I'd like to introduce a field that has become very influential during the last thirty years: behavioural economics. Traditional economics assumes that people are rational, in other words, that they weigh up costs and benefits carefully, and always choose what is best for them. Behavioural economists, on the other hand, combine economics with psychology, and they show that we frequently behave in ways that aren't rational at all, but which are, nevertheless, predictable.

Let me start with the history. The field is usually dated from the nineteen seventies, when two psychologists, Daniel Kahneman and Amos Tversky, began to publish a series of experiments about how people make decisions when they are uncertain. They found that we tend to rely on mental shortcuts, which they called heuristics. Most of the time, these shortcuts work well, and they allow us to make decisions quickly. But in certain situations, they lead to systematic errors, which Kahneman and Tversky called biases. Kahneman received the Nobel Prize in Economics in two thousand and two, and he would certainly have shared it with Tversky, but Tversky had died six years earlier, and the prize is not awarded after death.

I'll describe three of the best-known biases. The first is loss aversion. This is the finding that people feel a loss about twice as strongly as they feel a gain of the same size. For instance, if you lose twenty pounds, you'll feel more unhappy than you would feel happy if you found twenty pounds. Loss aversion helps to explain why people keep investments that are losing money, because selling them would turn a paper loss into a real one, and also why many shops advertise 'free returns', which makes you feel that you have nothing to lose.

The second bias is called anchoring. When we're asked to estimate a number, we are strongly influenced by any figure that we have been given beforehand, even if it's completely irrelevant. In one famous experiment, people spun a wheel which was fixed to stop on either ten or sixty-five, and were then asked what percentage of African countries are members of the United Nations. Those who saw the lower number gave much lower estimates, on average, than those who saw the higher number. Retailers use this when they display a high original price next to a sale price, to make the sale price seem more attractive.

The third is the default effect. People tend to stick with the option that is selected for them automatically, because changing it requires effort. A striking example is organ donation. In countries where people have to choose to join the donor register, the proportion who do so is often below twenty per cent. In countries where everybody is automatically included, unless they choose to leave, the proportion is over ninety per cent. The people in the two countries are not really so different in their attitudes; what differs is the default.

Now, why does this matter for policy? Governments have become very interested in what Richard Thaler and Cass Sunstein, two American academics, called 'nudges'. A nudge is a small change in the way choices are presented, which encourages people to make better decisions, without forbidding anything. For example, in Britain, workers are now automatically enrolled into a pension scheme, and they can leave it if they wish. Before this change, only about half of eligible employees were saving for retirement; afterwards, the number rose to around ninety per cent. Thaler also won the Nobel Prize, in two thousand and seventeen.

Some critics, however, raise objections. They argue that nudges are a form of manipulation, because people are being steered without their knowledge. Others say that the effects of nudges are often smaller than first reported, and that they distract attention from more fundamental reforms, such as changing the law. Supporters respond that nudges respect people's freedom, since all the options remain available, and that they are cheap and easy to introduce. I think both sides have a point, and I'd encourage you to think about where you would draw the line.

I'd also like to mention a methodological problem. Many of the original experiments were done on students in North America and Europe, and when they were repeated in other cultures, some effects turned out to be weaker, or to disappear completely. This reminds us to be careful when generalising from one group of people to the whole of humanity.

To summarise, behavioural economics doesn't claim that people are stupid. It claims that we have limited time, limited attention and limited willpower, and that the environment in which we choose can make a great difference to what we choose. For the next lecture, I'd like you to read the first two chapters of Thaler and Sunstein's book, and find one example of a nudge in your own daily life."""

PROB = [("A", "The seeds did not all sprout."), ("B", "The pots were in different positions."), ("C", "The soil was not identical."),
        ("D", "The ruler was not precise enough."), ("E", "No measure of variation was included."), ("F", "There were too few references.")]
OPT5 = lambda *t: list(zip("ABCDE", t))

PARTS = [
    {"title": "Section 1: Washing machine repair booking", "title_mn": "1-р хэсэг: Угаалгын машин засварын захиалга", "minutes": 8, "transcript": S1,
     "voices": {"Receptionist": "en-GB-Chirp3-HD-Leda", "Customer": "en-GB-Chirp3-HD-Kore"},
     "instructions": "Questions 1-10: Complete the repair booking form. Write ONE WORD AND/OR A NUMBER for each answer.",
     "instructions_mn": "1-10: Засварын захиалгын маягтыг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ба/эсвэл ТОО бичнэ.",
     "questions": [
         gap(0, "Surname: ______", ["mbeki"], "Spelled out."),
         gap(0, "Address: Flat 6, Cedar Court, ______ Avenue", ["linden"], "Not Cedar Avenue."),
         gap(0, "Postcode: NW3 ______", ["7rt", "7 rt"], "Read out in letters and numbers."),
         gap(0, "Make of machine: ______ (a front loader)", ["bosch"], "Bought six years ago."),
         gap(0, "Problem: grinding noise in the ______ cycle", ["spin"], "Then it stopped halfway."),
         gap(0, "Appointment day: ______ afternoon", ["wednesday"], "Thursday morning is the dentist."),
         gap(0, "Engineer's name: ______", ["karim"], "He will call 30 minutes before."),
         gap(0, "Call-out charge: £______", ["40", "forty"], "Includes the first half hour."),
         gap(0, "Guarantee on repairs: ______ days", ["90", "ninety"], "Parts and labour."),
         gap(0, "Please leave a visitor's ______ at the front door", ["permit"], "For parking the van."),
     ]},
    {"title": "Section 2: Farm visit introduction", "title_mn": "2-р хэсэг: Фермд зочлохын өмнөх танилцуулга", "minutes": 8, "transcript": S2,
     "voices": {"Farmer": "en-AU-Chirp3-HD-Charon"},
     "instructions": "Questions 11-14: Choose TWO letters, A-E for each pair.  Questions 15-20: Complete the notes. Write ONE WORD AND/OR A NUMBER for each answer.",
     "instructions_mn": "11-14: Хос тус бүрээс хоёр үсгийг (A-E) сонгоно уу.  15-20: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ба/эсвэл ТОО бичнэ.",
     "questions": [
         *multi(0, "n11", "Which TWO products does the farm sell?",
                OPT5("milk", "wool", "vegetables", "cheese", "honey"), "AB", "Milk, eggs and wool."),
         *multi(0, "n12", "Which TWO reasons does Dave give for opening the farm to visitors?",
                OPT5("The price of milk fell.", "He wanted to teach children.", "His father suggested it.", "The farm needed a new source of income.", "The council paid him to do so."), "AD",
                "The price of milk fell and they needed to find another way to make a living."),
         gap(0, "The cows are milked at six in the morning and at ______ in the afternoon.", ["4", "four", "4.00", "4pm"], "Visitors will see it at four."),
         gap(0, "Visitors must wash their hands before and after feeding the ______.", ["calves", "calf"], "Infections."),
         gap(0, "It is lambing season, so visitors may see a ______ being born.", ["lamb"], "No promises."),
         gap(0, "The tractor ride lasts about ______ minutes.", ["20", "twenty"], "Around the fields."),
         gap(0, "The farm uses ______ panels on the barn roof.", ["solar"], "Most of the electricity."),
         gap(0, "About four kilometres of ______ have been planted around the fields.", ["hedges", "hedge"], "A habitat for birds and insects."),
     ]},
    {"title": "Section 3: Lab report tutorial", "title_mn": "3-р хэсэг: Лабораторийн тайлангийн зөвлөгөө", "minutes": 7, "transcript": S3,
     "voices": {"Dr Weiss": "en-GB-Chirp3-HD-Aoede", "Oliver": "en-GB-Chirp3-HD-Puck", "Zara": "en-GB-Chirp3-HD-Zephyr"},
     "instructions": "Questions 21-25: Choose the correct letter, A, B or C.  Questions 26-30: Which problem does Dr Weiss identify in each part of the report? Choose FIVE answers from the box and write the correct letter, A-F.",
     "instructions_mn": "21-25: Зөв үсгийг сонгоно уу.  26-30: Доктор Вайс тайлангийн хэсэг тус бүрээс ямар асуудал олсон бэ? Хайрцгаас таван хариулт сонгон A-F үсгийг бичнэ үү.",
     "questions": [
         mcq(0, "How many seeds were planted altogether?", [("A", "20"), ("B", "40"), ("C", "80")], "B", "Twenty in each group."),
         mcq(0, "By the fourth week, the unfertilised plants", [("A", "had died"), ("B", "were smaller"), ("C", "had caught up with the others")], "C", "Some were even taller."),
         mcq(0, "Which explanation worries Dr Weiss more?", [("A", "too much fertiliser"), ("B", "the position of the pots"), ("C", "the type of seed")], "B", "It affects whether it was a fair test."),
         mcq(0, "Dr Weiss says that heights should be measured with", [("A", "a ruler marked in millimetres"), ("B", "a measuring tape"), ("C", "a digital scale")], "A", "Better for small plants."),
         mcq(0, "What does Dr Weiss suggest the conclusion should say?", [("A", "The fertiliser had no effect."), ("B", "No clear effect was shown and more research is needed."), ("C", "The fertiliser harmed the plants.")], "B", "Be more cautious."),
         ending(0, "Method: placing the pots", PROB, "B", "Some were closer to the window."),
         ending(0, "Method: the soil", PROB, "C", "Garden soil is not precise enough."),
         ending(0, "Results table", PROB, "D", "Heights to the nearest centimetre."),
         ending(0, "Graph", PROB, "E", "No standard deviation or range."),
         ending(0, "References", PROB, "F", "Only three, and two are websites."),
     ]},
    {"title": "Section 4: Lecture on behavioural economics", "title_mn": "4-р хэсэг: Зан үйлийн эдийн засгийн тухай лекц", "minutes": 7, "transcript": S4,
     "voices": {"Lecturer": "en-GB-Chirp3-HD-Puck"},
     "instructions": "Questions 31-40: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "31-40: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         gap(0, "Traditional economics assumes that people are ______.", ["rational"], "They weigh costs and benefits."),
         gap(0, "Mental shortcuts are called ______.", ["heuristics"], "Kahneman and Tversky."),
         gap(0, "Systematic errors caused by shortcuts are called ______.", ["biases", "bias"], "In certain situations."),
         gap(0, "People feel a loss about ______ as strongly as an equal gain.", ["twice", "two"], "Loss aversion."),
         gap(0, "Shops advertise free ______ so that customers feel they have nothing to lose.", ["returns"], "Loss aversion."),
         gap(0, "In the experiment about African countries, people spun a ______.", ["wheel"], "Anchoring."),
         gap(0, "Retailers display a high ______ price next to the sale price.", ["original"], "Anchoring."),
         gap(0, "Where people are automatically included on the ______ register, over ninety per cent take part.", ["donor"], "Default effect."),
         gap(0, "Workers in Britain are now automatically enrolled in a ______ scheme.", ["pension"], "A nudge."),
         gap(0, "Many original experiments used students in North America and ______.", ["europe"], "Weaker in other cultures."),
     ]},
]
