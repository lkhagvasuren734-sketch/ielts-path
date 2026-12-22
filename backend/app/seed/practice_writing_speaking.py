"""IELTS Practice, Practice Tests 1-4: Writing and Speaking. All prompts, figures, numbers and sample answers are our own.

WRITING[n] = {"task1": {prompt, svg, alt, model}, "task2": {prompt, model}}
SPEAKING[n] = {"part1": [(topic, [4 questions]) x3], "cue": cue card, "sample": Part 2 sample answer, "part3": [6 questions]}"""
from app.seed.ielts_writing_figs import line_chart, pie_pair, plan_pair, process

SUM = "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."

LINE_1 = line_chart("Weekly consumption of beef, chicken and fish per person, 1990-2020", [1990, 1995, 2000, 2005, 2010, 2015, 2020],
                    [("Beef", [230, 210, 190, 165, 140, 120, 100]), ("Chicken", [110, 140, 170, 200, 220, 240, 260]), ("Fish", [80, 78, 82, 85, 80, 84, 88])],
                    300, 50, "Grams per person per week")
PROC_2 = process("How olive oil is produced", ["Ripe olives are picked by hand or machine", "Leaves and small branches are removed", "Olives are washed in cold water",
                                               "Olives are crushed into a paste", "Paste is stirred slowly for 30 minutes", "Paste is pressed to remove the liquid",
                                               "Oil is separated from the water", "Oil is stored in tanks, then bottled"])
PIE_3 = pie_pair("How water was used in the average home (%)", "1990", "2020",
                 [("Toilet", 35), ("Showers and baths", 28), ("Washing clothes", 20), ("Kitchen", 10), ("Garden", 7)],
                 [("Toilet", 22), ("Showers and baths", 37), ("Washing clothes", 14), ("Kitchen", 12), ("Garden", 15)])
BEFORE_4 = [(10, 10, 150, 90, "Main building", "#fde8d8"), (170, 10, 150, 90, "Car park", "#e8e8f5"), (10, 110, 150, 80, "Playground", "#fff2c2"),
            (170, 110, 150, 180, "Sports field", "#e3efd8"), (10, 200, 150, 90, "Trees", "#cfe5cf")]
AFTER_4 = [(10, 10, 150, 90, "Main building", "#fde8d8"), (170, 10, 150, 90, "Library", "#d8e8f5"), (10, 110, 150, 80, "Playground", "#fff2c2"),
           (170, 110, 150, 80, "Sports field", "#e3efd8"), (170, 200, 150, 90, "Science block", "#f5d8e8"), (10, 200, 150, 90, "Car park", "#e8e8f5")]
PLAN_4 = plan_pair("Greenfield School in 2005 and today", "2005", "Today", BEFORE_4, AFTER_4)

WRITING = {
    1: {
        "task1": {
            "prompt": f"The graph shows how much beef, chicken and fish the average person in one country ate per week between 1990 and 2020. {SUM}",
            "svg": LINE_1,
            "alt": "Line graph of beef, chicken and fish eaten per person per week, 1990 to 2020.",
            "model": """The line graph compares the amounts of beef, chicken and fish that people in one country consumed each week over a period of thirty years, starting in 1990.

Overall, chicken replaced beef as the most popular of the three foods. While the consumption of beef fell steadily and that of chicken rose, the figure for fish hardly changed and remained the lowest throughout.

In 1990, the average person ate 230 grams of beef a week, which was more than twice the amount of chicken, at 110 grams. Over the following ten years the gap narrowed quickly. By 2000, beef had dropped to 190 grams and chicken had climbed to 170 grams, and at some point in the next five years chicken moved into first place.

This pattern continued until the end of the period. In 2020, consumption of chicken reached a peak of 260 grams, whereas beef stood at only 100 grams, less than half of its original level. Fish, by contrast, stayed between 78 and 88 grams in every year shown. As a result, by 2020 people were eating almost as much fish as beef.""",
        },
        "task2": {
            "prompt": "More and more people now work from home instead of travelling to an office. Do the advantages of this development outweigh the disadvantages?",
            "model": """Thanks to fast internet connections, a large number of employees no longer need to go to an office every day. Although this change has created some difficulties, I believe that its benefits are greater.

The main drawback of working from home is that it can be lonely. In an office, people chat over coffee, ask each other for help and gradually become friends. A video call cannot fully replace this, and new employees in particular may find it hard to learn how a company works when they rarely meet their colleagues. In addition, some people find that their job begins to fill the whole day. When the office is in the living room, it is tempting to answer one more email after dinner.

On the other hand, the advantages are considerable. The most obvious one is time. A person who spends an hour travelling in each direction gains ten hours a week, which can be used for exercise, sleep or family life. This is especially valuable for parents of young children. There are also savings. Employees spend less on transport and lunches, while companies can rent smaller offices. Finally, society as a whole benefits, because fewer cars on the road mean less traffic and cleaner air.

What is more, the disadvantages can be reduced, but the advantages would be lost if everybody returned to the office. Many firms now ask their staff to come in on one or two days a week, so that they can still meet in person. Others have made it a rule that nobody is expected to reply to messages in the evening.

In conclusion, working from home may lead to loneliness and longer hours, but these problems can be managed. The time and money that it saves, together with its effect on the environment, make it a positive development overall.""",
        },
    },
    2: {
        "task1": {
            "prompt": f"The diagram shows how olive oil is produced. {SUM}",
            "svg": PROC_2,
            "alt": "Process diagram with eight stages, from picking olives to bottling the oil.",
            "model": """The diagram illustrates the stages in the production of olive oil, from the picking of the fruit to the moment when the finished product is put into bottles.

Overall, the process consists of eight steps, which can be divided into three phases. The olives are first gathered and cleaned, they are then turned into a paste from which the liquid is taken, and finally the oil is separated, stored and bottled.

To begin with, ripe olives are picked, either by hand or by machine. Once they have been collected, any leaves and small branches are removed, and the fruit is washed in cold water.

In the second phase, the clean olives are crushed to form a thick paste. This is stirred slowly for thirty minutes, after which it is pressed so that the liquid can be extracted.

At this point, the liquid still contains both oil and water, and these have to be separated from each other. The oil is then kept in tanks before it is finally bottled. It is worth noting that no other ingredients are added at any stage, and that the only step for which a length of time is given is the stirring of the paste.""",
        },
        "task2": {
            "prompt": "Some people think that zoos are cruel and should be closed. Others believe that they are useful and help to protect wild animals. Discuss both views and give your own opinion.",
            "model": """Zoos have been popular with families for generations, but people increasingly ask whether it is right to keep animals in them. In this essay I will look at both sides of the argument before explaining why I think that good zoos should stay open.

Those who want to close zoos argue that wild animals suffer in captivity. An elephant may walk many kilometres a day in nature, yet in a zoo it may have a space no larger than a football pitch. Some animals show signs of stress, such as walking up and down for hours. Critics also say that zoos teach children the wrong lesson, namely that animals exist for our entertainment. In their opinion, a documentary film shows far more about natural behaviour than an animal behind glass can.

Supporters, however, point out that modern zoos do important work. Several species that had disappeared from the wild, including a type of wild horse in Mongolia, have been returned to it because zoos had kept and bred them. Zoos also pay for research and for the protection of natural areas, and much of this money comes from the tickets that visitors buy. Furthermore, seeing a real animal can create a feeling of wonder that no film can match, and people tend to protect what they care about.

In my view, both sides are partly right, because zoos differ enormously. Places where animals are kept in small cages simply to earn money should certainly be closed. Those that provide enough space, employ experts and take part in breeding programmes should be supported. Governments ought to set strict standards and inspect every zoo regularly.

In conclusion, although keeping animals in poor conditions is cruel, well-run zoos make a real contribution to the survival of wildlife. The solution is therefore to improve them, not to abolish them.""",
        },
    },
    3: {
        "task1": {
            "prompt": f"The pie charts show how water was used in the average home in one country in 1990 and 2020. {SUM}",
            "svg": PIE_3,
            "alt": "Two pie charts of household water use, 1990 and 2020.",
            "model": """The two pie charts compare the ways in which water was used in homes in a particular country in 1990 and thirty years later.

Overall, toilets were the largest user of water in the first year, but by 2020 they had been overtaken by showers and baths. The share used in the garden rose noticeably, while the proportion needed for washing clothes went down.

In 1990, just over a third of all household water, 35%, was used for flushing the toilet. Showers and baths were in second place with 28%, followed by the washing of clothes, which accounted for a fifth of the total. Only 10% was used in the kitchen, and the garden took the smallest share, at 7%.

By 2020, the situation had changed considerably. The figure for toilets had fallen by 13 percentage points to 22%, whereas showers and baths had grown to 37%, making them by far the largest category. Washing clothes also became less important, dropping to 14%. The garden, by contrast, more than doubled its share to 15% and was no longer in last place. The kitchen changed the least, with an increase of only 2 percentage points to 12%.""",
        },
        "task2": {
            "prompt": "Today, many people throw away things such as phones, clothes and furniture that could be repaired. Why does this happen? What can be done to encourage people to repair things?",
            "model": """In the past, a broken chair or a torn coat was usually mended, but nowadays it is more likely to end up in the rubbish. This essay will consider the reasons for this habit and suggest some ways of changing it.

The first reason is price. Many goods are now made in huge factories at a very low cost, so a new kettle may be cheaper than an hour of a repairer's time. A second cause is the way in which products are designed. Some phones are glued together so that the battery cannot be replaced, and manufacturers often stop selling spare parts after a few years. Finally, there is a cultural reason. Advertising constantly tells us that we need the latest model, and as fewer parents know how to sew or use tools, these skills are not passed on to their children.

Several steps could be taken to improve the situation. Governments could require companies to make products that can be opened and to supply parts for at least ten years. They could also reduce the tax on repairs, which would make them more attractive in comparison with buying something new. At a local level, volunteers in many towns already run "repair cafes", where people bring broken items and learn to mend them. Councils could support these by offering a free room and some basic tools. Schools have a part to play as well. If every pupil learned to sew on a button and change a plug, they would be less likely to throw things away as adults.

In conclusion, people replace things because it is cheap and easy, while repairing them is expensive and difficult. If laws, prices and education were used to turn this around, I am confident that many of us would be happy to go back to the habits of our grandparents.""",
        },
    },
    4: {
        "task1": {
            "prompt": f"The plans show Greenfield School in 2005 and how it looks today. {SUM}",
            "svg": PLAN_4,
            "alt": "Two plans of a school site, in 2005 and today.",
            "model": """The two plans show the layout of Greenfield School in 2005 and the changes that have been made to the site since then.

Overall, the school has gained two new buildings, a library and a science block. To make room for these, some of its green space has been lost, and the car park has been moved to a different position.

In 2005, there was only one building on the site, which stood in the north-west corner. To the east of it was a car park. The playground was located directly south of the main building, and beyond this, in the south-west corner, there was an area of trees. The whole of the south-eastern part of the site was taken up by a large sports field.

Today, the main building and the playground are still in the same places. However, the car park next to the main building has been replaced by a library. The trees in the south-west corner have been cut down, and cars are now parked there instead. The most striking change concerns the sports field, which is now less than half its former size, because a science block has been built at its southern end.""",
        },
        "task2": {
            "prompt": "Some people say that governments should not spend money on exploring space while there are still serious problems on Earth. To what extent do you agree or disagree?",
            "model": """Sending rockets into space costs billions of dollars, and it is often said that this money should be used to fight poverty or disease instead. I understand this feeling, but I largely disagree with it.

It is true that many problems on Earth are urgent. Millions of people do not have clean water, and hospitals in many countries lack basic equipment. To someone in that situation, photographs of a distant planet must seem like a luxury. I also agree that some projects, such as short trips into space for wealthy tourists, bring little benefit to anybody else and should not receive public money.

However, the argument assumes that space exploration does nothing for ordinary people, and this is simply wrong. Satellites help farmers to decide when to plant, warn coastal towns about storms and show us how fast the ice at the poles is melting. Rescue teams depend on them after an earthquake. Without the early space programmes, none of this would exist. In other words, space research is one of the tools with which we solve problems on Earth.

Another point is that the amounts involved are smaller than most people imagine. Even in the countries with the largest space programmes, they make up well under one per cent of what the government spends. If this money were taken away, there is no guarantee that it would go to the poor. It would probably disappear into other departments. Reducing waste in larger areas of the budget would achieve far more.

In conclusion, governments certainly have a duty to help those in need, and they should choose their space projects carefully. Nevertheless, abandoning space exploration would save relatively little and would cost us a great deal of useful knowledge. A sensible country can afford to do both.""",
        },
    },
}

SPEAKING = {
    1: {
        "part1": [("Sleep", ["How many hours do you usually sleep at night?", "Do you find it easy to get up in the morning?", "Do you ever sleep during the day? Why or why not?", "Did you sleep more when you were a child?"]),
                  ("Photographs", ["Do you like taking photographs? Why or why not?", "What do you usually take photographs of?", "Do you prefer to be in the picture or behind the camera?", "Do you ever print your photographs?"]),
                  ("Cooking", ["Can you cook well?", "Who does most of the cooking in your home?", "What was the first thing that you learned to cook?", "Would you like to take a cooking course?"])],
        "cue": "Describe an old object that is important to your family.\nYou should say:\n- what the object is\n- where it came from\n- where it is kept now\nand explain why it is important to your family.",
        "sample": """I'd like to talk about a sewing machine that used to belong to my great-grandmother. It's a heavy, black machine with gold letters on the side, and you work it with your foot, so it doesn't need any electricity.

She bought it when she was about twenty, with the first money that she'd ever earned. She made clothes for the neighbours, and that's how she supported her four children. My grandmother told me that she could hear it every night when she was falling asleep.

Now it's in the corner of our living room, under the window. We've put a plant on top of it, but it still works perfectly. My mother used it a few years ago when our modern machine broke down.

It's important to us because it reminds us how hard she worked. None of us would've had the lives that we have without it. I never met her, but when I touch the wheel, I feel that I know her a little. I'm sure we could sell it for a good price, but nobody in the family would even think of it.""",
        "part3": ["Why do people keep old things that they no longer use?", "Are young people in your country interested in old objects?", "Which modern objects do you think will be kept by future generations?",
                  "Do museums do enough to make history interesting for children?", "Is it better to learn about the past from objects or from books?", "Should valuable old objects belong to families or to the whole country?"],
    },
    2: {
        "part1": [("Walking", ["Do you walk a lot in your daily life?", "Where is a good place to go for a walk near your home?", "Do you prefer to walk alone or with somebody?", "Do you think that people walk less than they did in the past?"]),
                  ("Plants", ["Do you have any plants at home?", "Have you ever grown vegetables or flowers?", "Do people in your country like to give flowers?", "Would you like to have a garden in the future?"]),
                  ("Messages", ["Do you send a lot of messages every day?", "Do you prefer to write a message or to call?", "Have you ever sent a message to the wrong person?", "Do you ever write letters by hand?"])],
        "cue": "Describe a journey that did not go as planned.\nYou should say:\n- where you were going\n- who you were with\n- what went wrong\nand explain how you felt about it.",
        "sample": """I'm going to tell you about a train journey that I made two summers ago. I was going to the seaside with my cousin, and we'd booked a hotel for three nights.

The journey should've taken about four hours. We got on the train, found our seats and fell asleep almost immediately, because we'd got up at five. When I woke up, I looked out of the window and saw mountains, which was strange, since there aren't any mountains near the sea. It turned out that the train had divided into two halves at a station, and we were sitting in the wrong half.

We had to get off in a tiny village, and the next train back wasn't until the following morning. At first I was furious with myself, and my cousin was close to tears. But then the woman who ran the station cafe offered us a room, and her family invited us to have dinner with them. We ended up playing cards until midnight.

So although we lost a day at the beach, it's the part of the holiday that we still talk about. It taught me that a problem isn't always a disaster. Now I always listen to the announcements, though!""",
        "part3": ["What are the most common problems that people have when they travel?", "Is it better to plan every detail of a trip or to leave some things open?", "How has technology made travelling easier?",
                  "Do you think that people learn more from travelling or from studying?", "Why do some people prefer not to travel at all?", "How might the way we travel change in the next fifty years?"],
    },
    3: {
        "part1": [("Animals", ["What is your favourite animal? Why?", "Have you ever had a pet?", "What animals are common in your area?", "Would you like to work with animals?"]),
                  ("Colours", ["What is your favourite colour?", "What colour is your bedroom?", "Do you usually wear bright or dark colours?", "Did you like different colours when you were a child?"]),
                  ("Rain", ["Does it rain much where you live?", "What do you like to do on a rainy day?", "Do you always carry an umbrella?", "Has rain ever changed your plans?"])],
        "cue": "Describe a piece of advice that you received and found useful.\nYou should say:\n- who gave you the advice\n- what the advice was\n- what you did after you received it\nand explain why it was useful to you.",
        "sample": """The advice that I'd like to describe came from my first manager, when I was working in a restaurant during the summer holidays. I was eighteen and very nervous.

One evening I took the wrong food to three tables, one after another. I was running around trying to do everything at once. She took me into the kitchen and said, "When you're in a hurry, slow down." I thought that it was a joke, because the restaurant was full and people were waiting.

But she explained that it takes ten seconds to check an order, and ten minutes to put a mistake right. So I tried it. Before I left the kitchen, I stopped, read the order again and took a breath. I didn't make another mistake that night, and I actually finished earlier than usual.

I've used that advice ever since, especially in exams. I always spend the first minute just reading the question, while everybody around me is already writing. I think it was useful because it's so simple, and because it's the opposite of what you naturally want to do when you're under pressure. I've even passed it on to my younger brother, although I'm not sure that he listens to me.""",
        "part3": ["Who do young people usually ask for advice?", "Is it better to ask a friend or an expert for advice?", "Why do some people refuse to listen to advice?",
                  "Do older people always give better advice than younger people?", "How reliable is the advice that people find on the internet?", "Should schools give students more advice about choosing a career?"],
    },
    4: {
        "part1": [("Languages", ["How many languages can you speak?", "What do you find most difficult about learning English?", "Which other language would you like to learn?", "Is it easier to learn a language as a child?"]),
                  ("Noise", ["Is the place where you live quiet or noisy?", "What sounds do you like?", "Can you concentrate when there is noise around you?", "Do you think that cities are becoming noisier?"]),
                  ("Sweet things", ["Do you like sweet food?", "Do you eat more sweet things now than when you were a child?", "Is there a traditional sweet dish in your country?", "When do people in your country usually eat cake?"])],
        "cue": "Describe an outdoor activity that you enjoyed.\nYou should say:\n- what the activity was\n- where you did it\n- who you did it with\nand explain why you enjoyed it.",
        "sample": """I want to talk about the first time that I went camping by a lake, which was about three years ago. It was my friend's idea, and there were five of us from the same class.

The lake is roughly two hours from our city, and you have to walk the last few kilometres, because there isn't a road. We put up our tents near the water, which took us much longer than it should have, as none of us had read the instructions. In the afternoon we swam, although the water was freezing, and in the evening we made a fire and cooked potatoes in it. They were completely black on the outside, but I honestly think that they were the best potatoes I've ever eaten.

What I enjoyed most was the night. There weren't any lights, so we could see thousands of stars. We lay on the grass and talked for hours. There was no signal on our phones, and after a while we stopped looking at them.

I think that's really why I enjoyed it so much. In the city, we're always together but we're always busy with something else. There, we had nothing to do except enjoy each other's company. We've been back every summer since then.""",
        "part3": ["What outdoor activities are popular in your country?", "Do children today spend enough time outdoors?", "Why do some people prefer to spend their free time indoors?",
                  "How can cities give people more opportunities to be active outdoors?", "Are outdoor activities better than going to a gym?", "Should people have to pay to visit national parks?"],
    },
}
