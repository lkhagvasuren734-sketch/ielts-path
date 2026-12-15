"""B2 listening lessons, one per grammar unit (own content, English only). Longer, faster, and the answer is rarely
the first thing said: speakers correct themselves, change plans or give two figures."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

LISTEN = {
    "b2-question-formation": ("A radio phone-in",
        "Presenter: Welcome back to Morning Talk. Our guest is travel writer Diana Cole. Diana, do you know why so many people book holidays at the last minute? Diana: I'm not sure, but I'd say it's about flexibility. "
        "Presenter: Could you tell me what the cheapest month is for flying to Spain? Diana: Surprisingly, it's not August. It's early November, when nobody wants the beach. Presenter: Our first caller is Greg. Greg, go ahead. "
        "Greg: Hi. Who pays for your trips, and haven't you ever been disappointed? Diana: The magazine pays, and yes, I was once sent to a resort that hadn't been built yet! Presenter: Isn't that every traveller's nightmare? "
        "Diana: It is, which is why I always ask the hotel whether they've finished construction.",
        [M("According to Diana, the cheapest month to fly to Spain is", ["early November", "August", "June"], "early November"),
         M("Who pays for Diana's trips?", ["the magazine", "the hotels", "she does"], "the magazine"),
         M("What happened to Diana once?", ["She went to a resort that wasn't finished.", "She lost her luggage.", "She missed a flight."], "She went to a resort that wasn't finished."),
         TF("Diana thinks people book late because it is cheaper in August.", "False"), G("Diana asks hotels whether they've finished ___.", ["construction", "building"])]),
    "b2-comparatives-the-more": ("Choosing a flat",
        "Agent: So, have you decided, Mr and Mrs Holt? The flat on Maple Road is bigger, but the one in the old town is much closer to the station. Mrs Holt: The bigger it is, the more we'll pay for heating. "
        "Mr Holt: True, and the older the building, the more repairs it needs. Agent: The old-town flat has been renovated, so it's nowhere near as cold as it looks. Mrs Holt: It's by far the noisiest street, though. "
        "Agent: The later you stay up, the more you notice the bars, I admit. Mr Holt: The quieter it is, the better I sleep. Agent: Then Maple Road is slightly more expensive, but it's three times quieter. Mr Holt: We'll take Maple Road.",
        [M("Why does Mrs Holt worry about the bigger flat?", ["It costs more to heat.", "It is too far away.", "It has no garden."], "It costs more to heat."),
         M("What is the problem with the old-town flat?", ["The street is noisy.", "It needs repairs.", "It is too small."], "The street is noisy."),
         M("Which flat do they choose?", ["Maple Road", "the old town", "neither"], "Maple Road"),
         TF("The old-town flat has not been renovated.", "False"), G("Mr Holt says the quieter it is, the better he ___.", "sleeps")]),
    "b2-adjective-order-nouns": ("At the antique market",
        "Seller: Good morning. May I show you something? Customer: Yes, I'm looking for a gift for my grandmother. Seller: How about this beautiful old Chinese vase? Customer: It's lovely, but she already owns a large blue porcelain one. "
        "Seller: Then what about this small round silver mirror? It's from the nineteenth century. Customer: How much? Seller: Normally it's ninety pounds, but I can offer it for eighty. "
        "Customer: I'd rather have that tall thin wooden lamp. Seller: Ah, the lamp is a family heirloom, a fascinating story, actually. It belonged to a sea captain. Customer: I'll take the mirror, and perhaps the lamp next time.",
        [M("What does the grandmother already own?", ["a large blue porcelain vase", "a silver mirror", "a wooden lamp"], "a large blue porcelain vase"),
         M("How much is the mirror?", ["£80 after the offer", "£90 after the offer", "£100"], "£80 after the offer"),
         M("Who owned the lamp?", ["a sea captain", "a teacher", "a farmer"], "a sea captain"),
         TF("The customer buys the lamp.", "False"), G("The mirror is from the ___ century.", "nineteenth")]),
    "b2-past-perfect-continuous": ("The late train",
        "Passenger: Excuse me, how long had the train been waiting here? Guard: By the time we left, it had been standing at the platform for almost an hour. Passenger: I'd been sitting in the café, and nobody told me. "
        "Guard: The driver had been driving since four in the morning, so he'd been told to take a break. Passenger: That's reasonable. Where had we been heading before the delay? Guard: Edinburgh. "
        "But because it had been snowing all night, the line had been closed for hours. Passenger: And now? Guard: We've been given a new driver, and we'll arrive about ninety minutes late.",
        [M("How long had the train been waiting?", ["almost an hour", "about ten minutes", "all night"], "almost an hour"),
         M("Why did the driver take a break?", ["He had been driving since four.", "He was ill.", "He lost the keys."], "He had been driving since four."),
         M("Why had the line been closed?", ["It had been snowing.", "There was a strike.", "There was a fire."], "It had been snowing."),
         TF("The train will arrive on time.", "False"), G("The train was heading to ___.", ["Edinburgh", "edinburgh"])]),
    "b2-adverb-position": ("A quiet start-up",
        "Interviewer: Your company has grown rapidly, hasn't it? Founder: Definitely. We almost closed in the first year, but we luckily won a big contract. Interviewer: Do you usually work from home? "
        "Founder: I rarely do. I always arrive early, and I never miss the Monday meeting. Interviewer: Obviously you've learned a lot. Founder: Surprisingly, the hardest lesson was to listen carefully. "
        "I used to speak first and think later. Interviewer: And what do you hardly ever do now? Founder: I hardly ever answer emails after eight, because I've finally learned that nothing is that urgent.",
        [M("What nearly happened in the first year?", ["The company almost closed.", "The company moved.", "The founder resigned."], "The company almost closed."),
         M("What does the founder never do?", ["miss the Monday meeting", "arrive early", "listen"], "miss the Monday meeting"),
         M("What was the hardest lesson?", ["listening carefully", "hiring people", "writing emails"], "listening carefully"),
         TF("The founder often works from home.", "False"), G("The founder hardly ever answers emails after ___.", ["eight", "8"])]),
    "b2-future-perfect": ("Goals for the year",
        "Adviser: By this time next year, what will you have achieved, Daniel? Daniel: I'll have finished my degree, and I'll have saved enough money to travel. Adviser: And by the age of thirty? "
        "Daniel: By then, I will have been working for five years, and I hope I'll have bought a small flat. Adviser: Will you have started a family? Daniel: Probably not. By thirty I won't have had time for that. "
        "Adviser: That's an ambitious plan. Daniel: I know, but by the end of next month I will have made a detailed budget, and by the summer I'll have applied to three universities abroad.",
        [M("What will Daniel have done by next year?", ["finished his degree", "bought a flat", "started a family"], "finished his degree"),
         M("How long will he have been working by thirty?", ["five years", "ten years", "two years"], "five years"),
         M("What will he have done by the end of next month?", ["made a budget", "applied abroad", "saved enough"], "made a budget"),
         TF("Daniel expects to have a family by thirty.", "False"), G("By the summer he'll have applied to three universities ___.", "abroad")]),
    "b2-future-perfect-continuous": ("A big anniversary",
        "Presenter: Next month the town orchestra will celebrate a remarkable milestone. Conductor: By then we'll have been performing together for fifty years. Presenter: Some members have been there from the start. "
        "Conductor: Yes, our oldest violinist, Mr Frost, will have been playing in the orchestra for forty-eight years. Presenter: And what will you have been doing all week? Conductor: We'll have been rehearsing every evening since Monday, "
        "so we'll be exhausted but happy. Presenter: Will the concert be broadcast? Conductor: Yes, by eight o'clock the radio team will have been setting up for six hours.",
        [M("How long will the orchestra have been performing?", ["fifty years", "forty-eight years", "twenty years"], "fifty years"),
         M("How long will Mr Frost have been playing?", ["forty-eight years", "fifty years", "thirty years"], "forty-eight years"),
         M("What will the orchestra have been doing since Monday?", ["rehearsing every evening", "touring", "recording"], "rehearsing every evening"),
         TF("The concert will not be broadcast.", "False"), G("The radio team will have been setting up for ___ hours.", ["six", "6"])]),
    "b2-twelve-tenses-review": ("Local news bulletin",
        "Newsreader: Good evening. Police are investigating a break-in that happened at the City Library last night. Officials say that thieves had been watching the building for days before they broke in. "
        "Nothing valuable was taken, but a rare map has been damaged. Reporter: I'm outside the library now, where staff have been cleaning since the morning. The manager says the library will reopen on Thursday. "
        "Newsreader: Meanwhile, the mayor is announcing a new security plan tomorrow. By the end of the month, cameras will have been installed in every public building. Reporter: Many residents think it's overdue. "
        "Newsreader: And now the weather.",
        [M("When did the break-in happen?", ["last night", "last week", "this morning"], "last night"),
         M("What was damaged?", ["a rare map", "a computer", "a window only"], "a rare map"),
         M("When will the library reopen?", ["on Thursday", "tomorrow", "next month"], "on Thursday"),
         TF("Thieves took many valuable books.", "False"), G("Cameras will have been installed in every public building by the end of the ___.", "month")]),
    "b2-reported-questions": ("A police statement",
        "Officer: Mrs Rose, I'll summarise what the witness told us. She asked me whether the case was serious. Then she wanted to know if she had to go to court. I explained that she might be called later. "
        "She also asked how long the investigation would take, and I told her that I didn't know. Finally she asked where she could find the report, and I said it would be online by Friday. "
        "Mrs Rose: Did she ask about her name appearing in the newspapers? Officer: Yes, she wondered whether it would, and I assured her that it wouldn't. After that she asked if she could bring a friend to the next meeting, and I said that would be fine.",
        [M("What did the witness want to know first?", ["whether the case was serious", "how long it would take", "where to find the report"], "whether the case was serious"),
         M("What did the officer say about court?", ["She might be called later.", "She must go tomorrow.", "She would never go."], "She might be called later."),
         M("What was she told about the newspapers?", ["Her name wouldn't appear.", "Her name would appear.", "Nothing was said."], "Her name wouldn't appear."),
         TF("The officer knew how long the investigation would take.", "False"), G("The report will be online by ___.", ["Friday", "friday"])]),
    "b2-reporting-verbs": ("The meeting that went wrong",
        "Colleague: What happened in the budget meeting? Manager: Well, Carl admitted that he had overspent, and he promised to repay the money. Sandra accused him of hiding the figures, but he denied lying. "
        "Colleague: Did anyone suggest a solution? Manager: Mr Park advised us to hire an outside auditor, and Sandra agreed to help. Carl refused to apologise at first, then he apologised in writing. "
        "Colleague: So who warned you about the problem? Manager: Actually, it was the accountant. She reminded me to check the invoices, but I forgot. Colleague: Typical! Manager: I know. I've offered to take responsibility.",
        [M("What did Carl admit?", ["He had overspent.", "He had lied.", "He had resigned."], "He had overspent."),
         M("What did Mr Park advise?", ["hiring an outside auditor", "firing Carl", "cancelling the project"], "hiring an outside auditor"),
         M("Who reminded the manager to check the invoices?", ["the accountant", "Sandra", "Mr Park"], "the accountant"),
         TF("Carl never apologised.", "False"), G("The manager offered to take ___.", ["responsibility", "the blame"])]),
    "b2-third-conditional": ("The missed opportunity",
        "Helen: Did you hear about Mark's job interview? Peter: Yes. If he had left home ten minutes earlier, he wouldn't have missed the train. Helen: And if he had phoned the company, they might have waited for him. "
        "Peter: Exactly. But his phone had run out of battery. Helen: If I had been in his position, I would have taken a taxi. Peter: A taxi would have cost a fortune, and it wouldn't have arrived in time anyway because of the roadworks. "
        "Helen: It's a shame, because he had prepared for weeks. Peter: Yes, and if the company had been a little more flexible, none of this would have mattered. Helen: So what happens now? Peter: They've promised him a second interview next week.",
        [M("Why did Mark miss the train?", ["He left home too late.", "The train was cancelled.", "He lost his ticket."], "He left home too late."),
         M("Why didn't Mark phone the company?", ["His battery had run out.", "He forgot the number.", "He was embarrassed."], "His battery had run out."),
         M("Why wouldn't a taxi have helped?", ["Roadworks would have delayed it.", "It was too expensive to book.", "There were none."], "Roadworks would have delayed it."),
         TF("Mark has lost the chance of the job completely.", "False"), G("Mark will have a second interview next ___.", "week")]),
    "b2-mixed-conditionals": ("A career change",
        "Interviewer: You were a lawyer for ten years. If you had enjoyed it, would you still be one? Chef: Probably, but if I hadn't left, I wouldn't be running this restaurant now. "
        "Interviewer: Do you regret anything? Chef: If I'd started cooking earlier, I'd have a bigger reputation today. If I weren't so stubborn, I might have asked for advice. "
        "Interviewer: What would you do differently? Chef: If I had known how hard the hours were, I wouldn't have opened two restaurants at once. But I wouldn't have met my partner if I hadn't taken that chance. "
        "Interviewer: What would your life be like if you'd stayed in law? Chef: I'd be richer, but I'd be miserable.",
        [M("What did the chef do for ten years?", ["worked as a lawyer", "cooked", "taught"], "worked as a lawyer"),
         M("What does the chef regret?", ["not starting cooking earlier", "opening one restaurant", "changing careers"], "not starting cooking earlier"),
         M("What mistake did the chef make?", ["opening two restaurants at once", "hiring a partner", "moving to the city"], "opening two restaurants at once"),
         TF("The chef thinks he would be happier as a lawyer.", "False"), G("If he had stayed in law, he'd be ___ but miserable.", "richer")]),
    "b2-wish-if-only": ("Regrets and wishes",
        "Interviewer: You are famous now, but do you ever have regrets? Singer: Of course. I wish I had finished university. My parents begged me to stay, and I wish I had listened. "
        "Interviewer: And what about your life today? Singer: I wish I had more free time. If only I could spend a whole weekend at home. Interviewer: Do you wish you lived in a quieter place? "
        "Singer: Not really. I wish people would stop following me, but I love the city. Interviewer: What advice would you give to young musicians? Singer: Finish your studies first, because nothing is more valuable than a safety net. If only someone had told me that at eighteen.",
        [M("What does the singer regret?", ["not finishing university", "leaving the city", "choosing music"], "not finishing university"),
         M("What does the singer want people to stop doing?", ["following them", "writing about them", "phoning them"], "following them"),
         M("What is the singer's advice?", ["finish your studies first", "move abroad", "stay in the city"], "finish your studies first"),
         TF("The singer would like to move somewhere quieter.", "False"), G("The singer's parents ___ them to stay at university.", ["begged", "urged", "asked"])]),
    "b2-be-used-to": ("A new country",
        "Interviewer: Elena, you moved from Peru to Norway two years ago. Elena: Yes, and I still haven't got used to the dark winters. Interviewer: What about the food? Elena: I'm used to it now. "
        "At first I wasn't used to eating fish for breakfast, but now I'm getting used to it. Interviewer: And the language? Elena: I'm not used to speaking it all day, so by evening I'm tired. "
        "Interviewer: Are you used to the cold? Elena: Not at all, although my children are used to it already. They used to live near the beach, but now they love skiing.",
        [M("What hasn't Elena got used to?", ["the dark winters", "the food", "the language"], "the dark winters"),
         M("What is she getting used to?", ["eating fish for breakfast", "skiing", "the cold"], "eating fish for breakfast"),
         M("Why is she tired by evening?", ["She speaks the language all day.", "She skis.", "She works at night."], "She speaks the language all day."),
         TF("Her children enjoy skiing.", "True"), G("Elena moved from Peru to ___.", ["Norway", "norway"])]),
    "b2-past-modals-deduction": ("Who took the laptop?",
        "Manager: Someone has taken the laptop from the meeting room. Assistant: It can't have been Tom. He was on holiday all week. Manager: It might have been the cleaner. "
        "Assistant: She must have seen it, but she wouldn't have taken it. She's very honest. Manager: Then it could have been a visitor. Assistant: Yes, the visitors' list shows that a technician came yesterday. "
        "He may have borrowed it for repairs. Manager: He should have asked first! Assistant: In any case, someone ought to have locked the room. Manager: You're right. From now on, I'll have the key kept at reception.",
        [M("Why can't it have been Tom?", ["He was on holiday.", "He was ill.", "He was in a meeting."], "He was on holiday."),
         M("What does the assistant think about the cleaner?", ["She wouldn't have taken it.", "She must have taken it.", "She was away."], "She wouldn't have taken it."),
         M("Who may have borrowed the laptop?", ["a technician", "a student", "the manager"], "a technician"),
         TF("The manager knows for certain who took the laptop.", "False"), G("The key will be kept at ___.", "reception")]),
    "b2-verbs-of-the-senses": ("At the perfume counter",
        "Assistant: Would you like to try this one? It smells of orange and vanilla. Customer: It smells wonderful, but it looks rather expensive. Assistant: It feels luxurious, too, doesn't it? The bottle is made of glass. "
        "Customer: It sounds like a wise investment, but I'm allergic to some flowers. Assistant: Then this fresh one may suit you. It tastes of nothing, of course, but people say it seems light and clean. "
        "Customer: I heard someone say that one gives them a headache. Assistant: That sounds strange. Let me spray a little on paper. Customer: Hmm, it smells like soap. I prefer the first.",
        [M("What does the first perfume smell of?", ["orange and vanilla", "soap", "flowers"], "orange and vanilla"),
         M("Why is the customer careful?", ["She is allergic to some flowers.", "She dislikes vanilla.", "She has no money."], "She is allergic to some flowers."),
         M("What does the second perfume smell like?", ["soap", "oranges", "vanilla"], "soap"),
         TF("The customer buys the fresh one.", "False"), G("The bottle is made of ___.", "glass")]),
    "b2-passive-advanced": ("A news report",
        "Presenter: Good evening. A new museum is believed to have been built in the north of the city. Reporter: Yes. The museum is said to be the largest in the country, and it is expected to attract a million visitors a year. "
        "Presenter: Who was it designed by? Reporter: By a young architect who is thought to be only thirty. The opening ceremony is being prepared at the moment, and the president is going to be invited. "
        "Presenter: Has the date been fixed? Reporter: It hasn't been announced yet. Presenter: Is the area expected to change much? Reporter: Yes. New cafés and shops are being planned nearby, and house prices are thought to be rising already.",
        [M("How many visitors are expected each year?", ["a million", "a hundred thousand", "ten thousand"], "a million"),
         M("Who designed the museum?", ["a young architect", "a famous artist", "the president"], "a young architect"),
         M("What is happening to house prices nearby?", ["They are thought to be rising.", "They are falling.", "They are fixed."], "They are thought to be rising."),
         TF("The opening date has been announced.", "False"), G("The museum is said to be the ___ in the country.", "largest")]),
    "b2-have-something-done": ("At the garage",
        "Mechanic: Good morning. How can I help? Customer: I need to have my car serviced, and I'd like to have the brakes checked as well. Mechanic: Certainly. Have you had the oil changed recently? "
        "Customer: No. I had the tyres replaced in March, but not the oil. Mechanic: We can do everything today. You'll have it done by five. Customer: Perfect. I'm also having my windows tinted next week, so I'd like a price for that. "
        "Mechanic: Do you also want to have the air conditioning looked at? Customer: Not this time, but I'll have it inspected before the summer. Mechanic: Then we'll keep a note on your file.",
        [M("What does the customer want to have checked?", ["the brakes", "the lights", "the windows"], "the brakes"),
         M("What did the customer have replaced in March?", ["the tyres", "the oil", "the brakes"], "the tyres"),
         M("When will the air conditioning be inspected?", ["before the summer", "today", "next week"], "before the summer"),
         TF("The customer has already had the oil changed.", "False"), G("The windows will be tinted next ___.", "week")]),
    "b2-contrast-purpose": ("Planning the campaign",
        "Director: Although sales were good last year, we still need a new campaign. Designer: Despite the high sales, our social media numbers are falling. Director: We'll hire an influencer in order to reach younger customers. "
        "Designer: Even though it's expensive, it's worth trying. Director: We'll film the advert in the city so that people recognise the places. Designer: However, we must keep the budget low. "
        "Whereas last year we spent a lot on printing, this year it will all be online. Director: Finally, we'll test two versions of the advert so that we can see which one works better. Designer: Even though that doubles the work, it will give us real data.",
        [M("Why will they hire an influencer?", ["to reach younger customers", "to cut costs", "to print leaflets"], "to reach younger customers"),
         M("What is falling?", ["social media numbers", "sales", "the budget"], "social media numbers"),
         M("Why will they test two versions?", ["to see which works better", "to save money", "to please the director"], "to see which works better"),
         TF("This year most of the campaign will be printed.", "False"), G("They will film the advert in the ___.", "city")]),
    "b2-uncountable-quantifiers": ("Supermarket complaints",
        "Customer: Excuse me, I'd like to speak to the manager. There's hardly any fresh bread this morning, and not much fruit either. Manager: I'm sorry. We've had a great deal of trouble with deliveries. "
        "Customer: Also, I bought a bag of rice yesterday, and there were several holes in it. Manager: We'll refund you. Is there any other problem? Customer: Yes, there's too much noise from the music. "
        "Manager: I'll tell the staff. We're short of staff at the moment, and a lot of customers have complained about the queues. Customer: A little patience would help, I suppose. Manager: Thank you, and please accept a small gift voucher.",
        [M("What is there hardly any of?", ["fresh bread", "rice", "music"], "fresh bread"),
         M("What was wrong with the rice?", ["There were holes in the bag.", "It was old.", "It was too expensive."], "There were holes in the bag."),
         M("What does the manager offer?", ["a gift voucher", "a free meal", "a discount card"], "a gift voucher"),
         TF("The store has too many staff.", "False"), G("The customer complains about too much ___ from the music.", "noise")]),
    "b2-articles-advanced": ("A walking holiday",
        "Guide: Welcome. We start in the Lake District, which is in the north of England. Tomorrow we'll climb the highest mountain, Scafell Pike. Tourist: Is the weather usually good? "
        "Guide: The weather changes quickly. Bring a waterproof jacket and the right boots. Tourist: Do we need a map? Guide: A map is useful, but the paths are well marked. In the evening we'll stay at an inn by the river. "
        "Tourist: What's the food like? Guide: Excellent. The innkeeper is the best cook in the valley. Tourist: And on the last day? Guide: We'll visit a village where the poet Wordsworth lived.",
        [M("What will they climb tomorrow?", ["Scafell Pike", "Snowdon", "Ben Nevis"], "Scafell Pike"),
         M("What should they bring?", ["a waterproof jacket and boots", "a tent", "climbing ropes"], "a waterproof jacket and boots"),
         M("Where will they stay in the evening?", ["at an inn by the river", "in a tent", "in a hotel in town"], "at an inn by the river"),
         TF("The paths are not well marked.", "False"), G("On the last day they'll visit a village where the poet ___ lived.", "Wordsworth")]),
    "complex-sentences-essay": ("A lecture on urban growth",
        "Lecturer: Good morning. Today I'd like to look at the causes of urban growth, which is one of the most significant trends of the last century. "
        "Firstly, people move to cities in search of work. Although rural life offers space and fresh air, it often provides fewer opportunities. Secondly, cities concentrate services such as hospitals and universities, so families who need them tend to settle nearby. "
        "However, rapid growth brings problems. If a city expands faster than its infrastructure, housing becomes expensive and traffic becomes dangerous. Some governments respond by building new towns, whereas others invest in public transport. "
        "To sum up, urban growth is neither wholly good nor bad: it depends on how well it is planned. Next week we'll look at examples from three continents.",
        [M("According to the lecturer, people move to cities mainly to", ["find work", "escape pollution", "avoid taxes"], "find work"),
         M("What happens if a city expands faster than its infrastructure?", ["Housing becomes expensive.", "Wages rise.", "Traffic disappears."], "Housing becomes expensive."),
         M("How do some governments respond?", ["by building new towns", "by closing cities", "by raising taxes only"], "by building new towns"),
         TF("The lecturer believes urban growth is always harmful.", "False"), G("Next week they will look at examples from three ___.", "continents")]),
}
