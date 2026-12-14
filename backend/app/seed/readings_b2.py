"""B2 reading lessons (own texts, ~130-170 words). One per unit slug."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

READINGS = {
    "b2-question-formation": ("A tough interview",
        "Few people enjoy job interviews, but Delger's was unusually demanding. The panel asked her who had inspired her to study law, and what she would do if a client lied to her. "
        "She was also asked whether she had ever failed at anything, and how she had dealt with it. 'Which skill do you think is most important for a lawyer?' one panellist wanted to know. "
        "Delger paused. 'Listening,' she answered. 'Without it, you can't ask the right questions.' The panel nodded. At the end, she was invited to ask questions of her own. "
        "'What are the biggest challenges the firm is facing?' she asked. 'And who would I be working with?' She left feeling that the conversation had gone better than she had feared.",
        [M("What did the panel ask about her motivation?", ["who had inspired her to study law", "why she wanted money", "where she lived"], "who had inspired her to study law"), M("Which skill does Delger consider most important?", ["listening", "speaking", "writing"], "listening"),
         TF("Delger was not allowed to ask questions.", "False"), M("How did she feel at the end?", ["The interview had gone better than feared.", "She was disappointed.", "She was angry."], "The interview had gone better than feared."), G("Without listening, you can't ask the right ___.", "questions")]),
    "b2-comparatives-the-more": ("The more, the merrier?",
        "The more time people spend online, the less they seem to talk face to face. Many teachers say that the younger the children are when they get a phone, the harder it is for them to concentrate. "
        "Yet the situation is not entirely bleak. The more we learn about technology, the better we can use it. A recent survey found that students who used apps for revision were slightly more successful than those who didn't, "
        "although the difference was far smaller than companies claimed. 'The sooner schools teach digital habits, the safer children will be,' says one expert. "
        "Even so, the research is not yet clear. The longer it continues, the more reliable its conclusions will become.",
        [M("What happens when people spend more time online?", ["They talk face to face less.", "They sleep more.", "They read more."], "They talk face to face less."), M("What did the survey find?", ["Students using apps did slightly better.", "Apps harmed marks.", "Nothing changed."], "Students using apps did slightly better."),
         TF("The difference was larger than companies claimed.", "False"), M("What does the expert recommend?", ["Teach digital habits early.", "Ban phones.", "Stop research."], "Teach digital habits early."), G("The longer the research continues, the more ___ its conclusions will be.", "reliable")]),
    "b2-adjective-order-nouns": ("The market stall",
        "On Saturdays, my grandmother sells her handmade goods at the local market. Her stall is full of beautiful old wooden toys, small round woollen hats and lovely long silk scarves. "
        "The rich and the poor all come to look at them. 'The young want modern designs,' she says, 'while the old prefer traditional ones.' "
        "Last week a tall young foreign tourist bought two big red cotton bags. 'The English are always polite,' my grandmother says. "
        "She has a small blue metal box where she keeps her money. 'It's an interesting job,' she tells me, 'and a very sociable one. I wouldn't give it up for anything.'",
        [M("Where does the grandmother sell her goods?", ["at the local market", "in a shop", "online"], "at the local market"), M("What did the tourist buy?", ["two big red cotton bags", "woollen hats", "silk scarves"], "two big red cotton bags"),
         TF("She keeps her money in a wooden box.", "False"), M("What does she say about the young?", ["They want modern designs.", "They don't buy.", "They prefer old toys."], "They want modern designs."), G("She keeps her money in a small blue ___ box.", "metal")]),
    "b2-past-perfect-continuous": ("The accident",
        "When the ambulance arrived, the driver had been lying in the road for almost twenty minutes. Witnesses said that he had been driving too fast because he had been trying to reach the airport on time. "
        "It had been raining heavily all afternoon, and the road had been getting more slippery by the hour. A passer-by who had been walking her dog saw the car lose control. "
        "'I'd been thinking about turning back when I heard the noise,' she said. Luckily, the driver had been wearing his seat belt. He was taken to hospital, where doctors said he had been very fortunate. "
        "Police are still investigating what had been causing him to hurry so much.",
        [M("How long had the driver been lying in the road?", ["almost twenty minutes", "two hours", "one minute"], "almost twenty minutes"), M("Why had he been driving fast?", ["He was trying to reach the airport.", "He was late for work.", "He was chased."], "He was trying to reach the airport."),
         TF("The weather had been dry all day.", "False"), M("Why was he fortunate?", ["He had been wearing a seat belt.", "He had a new car.", "It was a short trip."], "He had been wearing a seat belt."), G("A passer-by had been walking her ___.", "dog")]),
    "b2-adverb-position": ("A change of career",
        "Four years ago, Enkhbat suddenly decided to leave his job. He had always dreamed of running a restaurant, and he quickly found a small place in the city centre. "
        "He didn't open it immediately, however; he spent six months carefully planning the menu. 'I rarely sleep more than five hours,' he admits. Fortunately, the restaurant was an instant success. "
        "People still queue outside at weekends. 'I definitely made the right choice,' he says, 'although it hasn't always been easy.' "
        "He hardly ever takes a day off, and he almost never eats at home. Strangely enough, his wife says he is happier than before. 'He probably works harder now, but he certainly smiles more.'",
        [M("What did Enkhbat do four years ago?", ["He left his job.", "He retired.", "He moved abroad."], "He left his job."), M("How long did he plan the menu?", ["six months", "two weeks", "two years"], "six months"),
         TF("He often takes days off.", "False"), M("What does his wife say?", ["He smiles more.", "He sleeps more.", "He is richer."], "He smiles more."), G("The restaurant was an instant ___.", "success")]),
    "b2-future-perfect": ("By the year 2040",
        "By 2040, many experts predict that scientists will have developed cheaper solar panels, and most cities will have introduced electric buses. "
        "By this time next year, I will have finished my degree, and by the time I'm thirty I will have saved enough for a flat. "
        "My brother, on the other hand, won't have found a permanent job by then, because he wants to travel. 'By next summer I'll have visited ten countries,' he boasts. "
        "Will we have solved the problem of plastic waste by 2040? Optimists say we will have made great progress. Pessimists answer that nothing will have changed unless we act now.",
        [M("What will scientists have developed by 2040?", ["cheaper solar panels", "flying cars", "robot teachers"], "cheaper solar panels"), M("What will the writer have finished by next year?", ["a degree", "a book", "a flat"], "a degree"),
         TF("The brother will have found a permanent job.", "False"), M("What do pessimists say?", ["Nothing will have changed unless we act now.", "Everything will be solved.", "We will have no time."], "Nothing will have changed unless we act now."), G("By next summer the brother will have visited ten ___.", "countries")]),
    "b2-future-perfect-continuous": ("A long marriage",
        "'By the time we celebrate our anniversary next month, we will have been living in this house for forty years,' says Oyuna. 'By then, my husband will have been working at the same school for thirty-five years.' "
        "Next March she will have been teaching piano for exactly half a century. 'I'll have been playing for even longer,' she says. "
        "Her granddaughter, who will have been studying music in Vienna for three years by September, plans a surprise concert. 'By the end of the evening, we will have been laughing and crying for hours,' Oyuna jokes. "
        "'What will we have been doing by the time we are ninety? Probably the same things.'",
        [M("How long will they have lived in the house next month?", ["forty years", "twenty years", "ten years"], "forty years"), M("What does Oyuna teach?", ["piano", "English", "maths"], "piano"),
         M("Where does the granddaughter study?", ["in Vienna", "in Paris", "in Seoul"], "in Vienna"), TF("The anniversary is next year.", "False"), G("Next March she will have been teaching piano for half a ___.", "century")]),
    "b2-twelve-tenses-review": ("A day in the life of a pilot",
        "Aigerim has been a pilot for ten years. She usually gets up at four, because her flights leave early. Today she is flying to Tokyo, and she has already checked the weather. "
        "When she was a child, she used to watch planes land and dream about flying. She had been studying for five years when she got her licence. "
        "Right now she is sitting in the cockpit and talking to the crew. By the time they land, she will have been working for eleven hours. "
        "Next year she is going to start training as an instructor. 'I will have taught my first student by December,' she says. 'I've never been more excited about my career.'",
        [M("How long has Aigerim been a pilot?", ["ten years", "five years", "one year"], "ten years"), M("Where is she flying today?", ["to Tokyo", "to Seoul", "to London"], "to Tokyo"),
         M("What is she going to do next year?", ["train as an instructor", "retire", "change jobs"], "train as an instructor"), TF("She used to watch planes as a child.", "True"), G("By the time they land, she will have been working for eleven ___.", "hours")]),
    "b2-reported-questions": ("Reporting from the courtroom",
        "The journalist told her editor what had happened in court. 'The judge asked the witness where he had been on the night of the accident. The witness said that he had been at home. "
        "The lawyer then asked him whether anybody could confirm this, and he replied that his neighbour could. The judge wanted to know why he hadn't told the police earlier. "
        "The witness explained that he had been afraid. The lawyer asked him to describe the car he had seen. He said it had been dark and he couldn't remember. "
        "Finally, the judge told everyone to return the next morning.' The editor asked her how long the trial was going to take. She said she didn't know.",
        [M("Where did the witness say he had been?", ["at home", "at work", "at the shop"], "at home"), M("Why hadn't he told the police earlier?", ["He had been afraid.", "He had forgotten.", "He was abroad."], "He had been afraid."),
         TF("The witness remembered the car clearly.", "False"), M("What did the judge tell everyone?", ["to return the next morning", "to go home for good", "to stay silent"], "to return the next morning"), G("The lawyer asked him to ___ the car.", "describe")]),
    "b2-reporting-verbs": ("A political meeting",
        "At the meeting, the mayor announced that the city would build a new library. One councillor admitted that the cost had been higher than expected, and another warned that taxes might rise. "
        "A local resident accused the council of wasting money, but the mayor denied that any money had been wasted. He promised to publish the accounts and insisted on being transparent. "
        "The head librarian suggested opening the building on Sundays, and several parents agreed to help with children's events. Someone complained about the noise of the building work, and the mayor apologised for the inconvenience. "
        "In the end, the council decided to vote the following week.",
        [M("What did the mayor announce?", ["a new library", "new taxes", "a new school"], "a new library"), M("What did the resident accuse the council of?", ["wasting money", "lying", "closing a park"], "wasting money"),
         TF("The mayor admitted that money had been wasted.", "False"), M("What did the librarian suggest?", ["opening on Sundays", "closing early", "charging fees"], "opening on Sundays"), G("The mayor ___ for the inconvenience.", "apologised")]),
    "b2-third-conditional": ("If only I had known",
        "'If I had listened to my teacher, I wouldn't have failed the exam,' admits Temuulen. 'If I hadn't stayed up all night playing games, I would have understood the questions.' "
        "He also regrets selling his bicycle. 'If I hadn't sold it, I could have cycled to work and saved money.' His sister disagrees. 'If you hadn't failed, you wouldn't have changed your habits,' she says. "
        "'And if you hadn't sold the bike, you wouldn't have bought the guitar.' Temuulen laughs. 'You're right. If I hadn't bought it, I wouldn't have met my band.' "
        "He now studies two hours every evening and says that, had he started earlier, he might have passed with distinction.",
        [M("Why did Temuulen fail?", ["He stayed up all night playing games.", "He was ill.", "He arrived late."], "He stayed up all night playing games."), M("What did he sell?", ["his bicycle", "his guitar", "his phone"], "his bicycle"),
         TF("He met his band because he bought a guitar.", "True"), M("How long does he study every evening now?", ["two hours", "ten minutes", "five hours"], "two hours"), G("If he hadn't failed, he wouldn't have ___ his habits.", "changed")]),
    "b2-mixed-conditionals": ("A different life",
        "'If I had accepted that job in Canada, I would be living there now,' says Munkh. 'I'd probably have a bigger salary, and my children would speak perfect English.' "
        "He looks out of the window. 'But if I were a different person, I wouldn't have made that decision in the first place.' His wife smiles. "
        "'If we hadn't stayed, we wouldn't have this house, and your mother wouldn't be so close.' Munkh nods. 'If I weren't so stubborn, I might have asked for a better salary here.' "
        "Their daughter, who is listening, says: 'If you had gone, I wouldn't be here — I wouldn't have met my best friend!' The family laughs, and the conversation ends.",
        [M("Where would Munkh be living if he had accepted the job?", ["in Canada", "in the UK", "in Korea"], "in Canada"), M("What does his wife say about staying?", ["They have a house and her mother nearby.", "They are poor.", "She regrets it."], "They have a house and her mother nearby."),
         TF("The daughter wishes they had gone to Canada.", "False"), M("What would Munkh have asked for if he weren't stubborn?", ["a better salary", "a new house", "a holiday"], "a better salary"), G("'If I were a different person, I wouldn't have made that ___,' says Munkh.", "decision")]),
    "b2-wish-if-only": ("Wishes",
        "Everyone has wishes. Tuya wishes she lived in a bigger flat, and her husband wishes he didn't have to work on Saturdays. Their son wishes he could play the drums, but the neighbours wish he wouldn't. "
        "'If only I had more free time,' says Tuya. 'I wish I had learned to drive when I was younger.' Her husband regrets not buying a car last year. 'I wish I had listened to you.' "
        "Their daughter wishes the weather were warmer. 'If only it would stop snowing!' she says. Grandfather, however, has a different view. 'I wish you would stop complaining and enjoy what you have,' he says. "
        "'When I was young, I wished for much less.'",
        [M("What does Tuya wish?", ["She lived in a bigger flat.", "She had a car.", "She worked less."], "She lived in a bigger flat."), M("What does the husband wish?", ["He didn't have to work on Saturdays.", "He had more money.", "He lived abroad."], "He didn't have to work on Saturdays."),
         TF("The neighbours wish the son would play the drums.", "False"), M("What does the grandfather want?", ["people to stop complaining", "more snow", "a new car"], "people to stop complaining"), G("'If only it would stop ___!' says the daughter.", "snowing")]),
    "b2-be-used-to": ("Settling in",
        "When Khulan moved to Seoul, she wasn't used to eating spicy food, and she couldn't get used to the crowded underground. Now, two years later, she has got used to both. "
        "'I am used to getting up early and walking everywhere,' she says. 'I'm still not used to the humid summers, though.' Her sister, who studies in Munich, had a different problem. "
        "'I wasn't used to the cold at first, but I got used to it. I'm used to cycling in the snow now!' Both sisters used to live in the same house, and they miss each other. "
        "'We're used to talking every day on the phone,' says Khulan, 'so the time difference is the hardest thing to get used to.'",
        [M("What wasn't Khulan used to at first?", ["spicy food", "cold weather", "long hours"], "spicy food"), M("What is she still not used to?", ["the humid summers", "the underground", "walking"], "the humid summers"),
         TF("Her sister studies in Seoul.", "False"), M("What is hardest for them to get used to?", ["the time difference", "the food", "the language"], "the time difference"), G("The sister is used to ___ in the snow.", "cycling")]),
    "b2-past-modals-deduction": ("Who took the cake?",
        "When Zaya came home, the birthday cake had disappeared. 'It can't have been the dog,' she said. 'He was outside all day.' 'It might have been Bat,' said her mother. 'He came while we were out.' "
        "'It can't have been Bat. He doesn't like sweet things,' said Zaya. They noticed chocolate on the carpet. 'Somebody must have carried the cake through the living room,' her mother said. "
        "Then they heard a noise from under the table. It was the cat, sitting on the missing cake! 'She must have jumped on the table when we left the window open,' Zaya said. "
        "Her mother sighed. 'We should have closed it. We'll have to buy another cake.'",
        [M("What had disappeared?", ["the birthday cake", "a pizza", "a book"], "the birthday cake"), M("Why can't it have been the dog?", ["He was outside all day.", "He was asleep.", "He doesn't eat cake."], "He was outside all day."),
         M("Who had taken the cake?", ["the cat", "Bat", "the dog"], "the cat"), TF("Zaya thinks Bat took it.", "False"), G("Somebody must have carried the cake through the ___.", "living room")]),
    "b2-verbs-of-the-senses": ("A strange restaurant",
        "The restaurant looked ordinary from outside, but inside it smelled wonderful. The soup tasted of garlic and herbs, and the bread felt warm and soft. 'This sounds like a good idea,' my friend said, hearing music from the kitchen. "
        "The waiter seemed nervous. 'Everything looks delicious,' I told him. The meat smelled slightly burnt, though. I tasted it carefully. It tasted strange, a bit like smoke. "
        "'It feels as if we are in someone's home,' my friend said. When the chef came out, he looked tired but proud. 'I know it seems unusual,' he said. 'I only cook what my grandmother used to make.' "
        "It sounded like a joke, but it was true.",
        [M("How did the soup taste?", ["of garlic and herbs", "sweet", "like fish"], "of garlic and herbs"), M("How did the waiter seem?", ["nervous", "angry", "bored"], "nervous"),
         TF("The meat smelled fresh.", "False"), M("What does the chef cook?", ["what his grandmother used to make", "foreign food", "only fish"], "what his grandmother used to make"), G("'It feels ___ we are in someone's home,' said the friend.", "as if")]),
    "b2-passive-advanced": ("A hidden masterpiece",
        "A painting that was thought to have been lost for two hundred years has been discovered in a small village church. It is believed to have been painted by a famous Dutch artist. "
        "The picture is being cleaned by experts, and it is expected to be shown to the public next spring. It is said that the work was hidden during a war and then forgotten. "
        "The church, which is being repaired, will be closed until the painting has been examined. Visitors are advised to book tickets early because large crowds are expected. "
        "A spokesperson said that the painting must be handled with great care. 'It would have been destroyed if it hadn't been found,' he added.",
        [M("Where was the painting found?", ["in a village church", "in a museum", "in a castle"], "in a village church"), M("When is it expected to be shown?", ["next spring", "next week", "in ten years"], "next spring"),
         TF("The painting is being cleaned by experts.", "True"), M("What will happen to the church?", ["It will be closed until the painting is examined.", "It will be sold.", "It will be demolished."], "It will be closed until the painting is examined."), G("The work was ___ during a war.", "hidden")]),
    "b2-have-something-done": ("Getting ready for the wedding",
        "Next month Sarnai is getting married, and she has had a lot done. She had her dress made by a tailor, and she is having her hair done on the morning of the wedding. "
        "Her mother has had the whole house painted, and the garden has been cleaned. 'We're having the food delivered by a restaurant,' she says. 'I have my shoes repaired, because they were broken.' "
        "Her brother is going to have his photo taken with the bride. Her father had his suit cleaned yesterday. 'I'd like to get my car washed before I drive her,' he says. "
        "Sarnai laughs. 'It's good to have so many things done for me. But next week I'll have to do the shopping myself!'",
        [M("Who made Sarnai's dress?", ["a tailor", "her mother", "a shop"], "a tailor"), M("What has the mother had done?", ["the house painted", "a new car", "a haircut"], "the house painted"),
         TF("The food will be cooked by Sarnai.", "False"), M("What does the father want to get done?", ["his car washed", "his house cleaned", "his suit made"], "his car washed"), G("Sarnai is having her hair ___ on the wedding morning.", "done")]),
    "b2-contrast-purpose": ("Why I changed my route",
        "Although I live only two kilometres from the office, I take a longer route to work. Despite the extra time, it's more relaxing. I go through the park in order to avoid the traffic. "
        "I leave early so as to enjoy the morning quiet. Even though it was raining last Monday, I still walked, whereas my colleague took a taxi. "
        "He spent more money, yet he arrived later than I did. While some people prefer driving, I'd rather walk to keep fit. "
        "I also carry a small notebook in case I get an idea on the way. In spite of what my friends think, I don't regret my choice. Nevertheless, I might try cycling to save even more time.",
        [M("Why does the writer go through the park?", ["to avoid the traffic", "to meet a friend", "to buy coffee"], "to avoid the traffic"), M("Who arrived later last Monday?", ["the colleague", "the writer", "the writer's friend"], "the colleague"),
         TF("The writer lives very far from the office.", "False"), M("Why does the writer carry a notebook?", ["in case of an idea", "for work", "for drawing"], "in case of an idea"), G("The writer might try ___ to save time.", "cycling")]),
    "b2-uncountable-quantifiers": ("Advice on moving house",
        "Moving house can be stressful, and you will need a lot of patience and a great deal of energy. Good advice is to start early. There is not much time left when you begin late. "
        "Pack the heavy items first, and don't buy too much new furniture. A few pieces of good furniture are better than a lot of cheap ones. "
        "Make sure you have enough boxes; some people forget to bring any. Little information is available about local rules, so ask the landlord. "
        "Neither the weather nor the traffic can be controlled, so allow plenty of time. Both teams of movers recommended taking photographs of everything. "
        "Most people say the experience was worth it, and every move teaches something new.",
        [M("What does moving house require?", ["a great deal of energy", "little work", "no planning"], "a great deal of energy"), M("What should you pack first?", ["the heavy items", "the light items", "the kitchen"], "the heavy items"),
         TF("There is a lot of information about local rules.", "False"), M("What do the movers recommend?", ["taking photographs", "driving fast", "buying cheap furniture"], "taking photographs"), G("Allow ___ of time because traffic cannot be controlled.", "plenty")]),
    "b2-articles-advanced": ("The history of the bicycle",
        "The bicycle is one of the most popular means of transport in the world. The first one, which had no pedals, was built in Germany in 1817. A man called Karl von Drais invented it to get around his master's gardens. "
        "Later, a French blacksmith added pedals. By the end of the century, a bicycle was cheap enough for ordinary workers to buy. In a few countries, the bicycle is still the main means of getting to work. "
        "Cycling has become popular in cities, and there is an increasing number of cycle lanes. The invention changed society: women, for example, gained a new kind of freedom. "
        "Today, the average cyclist saves money, and the planet benefits too.",
        [M("Where was the first bicycle built?", ["in Germany", "in France", "in Britain"], "in Germany"), M("Who added pedals?", ["a French blacksmith", "a German baker", "an English teacher"], "a French blacksmith"),
         TF("The first bicycle had pedals.", "False"), M("What changed for women?", ["They gained a new kind of freedom.", "They lost jobs.", "Nothing."], "They gained a new kind of freedom."), G("Karl von Drais built it to get around his master's ___.", "gardens")]),
    "complex-sentences-essay": ("Should cities ban cars?",
        "Some people believe that cars should be banned from city centres. Supporters argue that traffic causes pollution, which harms health, and that the space could be used for parks. "
        "Moreover, cities that have reduced traffic report fewer accidents. However, opponents claim that businesses would suffer if customers could not park nearby. "
        "While it is true that some shops might lose income, evidence suggests that pedestrians often spend more than drivers. In addition, good public transport can make up for the loss of cars. "
        "On balance, a complete ban seems unrealistic, but partial restrictions would bring clear benefits. Provided that buses and bicycles are improved, I believe the advantages outweigh the disadvantages.",
        [M("What do supporters of a ban say?", ["Traffic causes pollution.", "Cars are cheap.", "Parks are expensive."], "Traffic causes pollution."), M("What do opponents fear?", ["Businesses would suffer.", "Accidents would rise.", "Buses would be late."], "Businesses would suffer."),
         TF("The writer supports a complete ban.", "False"), M("What does the writer recommend?", ["partial restrictions", "no change", "more roads"], "partial restrictions"), G("Pedestrians often ___ more than drivers.", "spend")]),
}
