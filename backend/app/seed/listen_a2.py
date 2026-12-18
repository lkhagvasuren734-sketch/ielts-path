"""A2 listening lessons, one per grammar unit (own content, varied everyday settings).
slug -> (title, script, questions). Names used in questions are always spoken in the recording."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

LISTEN = {
    "past-simple": ("A weekend trip",
        "Sara: Hi Ben, you look tired. Did you have a busy weekend? Ben: Very! We drove to Lake Khovsgol on Friday night. Sara: Wow, that's far. Did you stay in a hotel? "
        "Ben: No, we stayed in a ger camp. On Saturday we rented bikes and cycled around the water. Sara: Did the weather help? Ben: It rained in the morning, but it was sunny by lunch. "
        "On Sunday my brother cooked fish on a fire, and we left at six. Sara: Did you take any photos? Ben: Hundreds, but I forgot my phone charger, so I only kept the best ones.",
        [M("How did Ben and his family sleep at the lake?", ["in a ger camp", "in a hotel", "in a tent"], "in a ger camp"),
         M("What did they do on Saturday?", ["They cycled around the lake.", "They went fishing.", "They drove home."], "They cycled around the lake."),
         M("When did the weather get better?", ["before lunch", "on Sunday evening", "at night"], "before lunch"),
         TF("Ben's brother cooked on Sunday.", "True"), G("Ben forgot his phone ___.", "charger")]),
    "a2-past-simple-questions": ("At the lost property office",
        "Clerk: Good afternoon. How can I help? Lucy: I lost my backpack on the number twelve bus. Clerk: When did you lose it? Lucy: This morning, around eight. I got off at the market and noticed it was gone. "
        "Clerk: What did it look like? Lucy: It was dark green, with a small yellow badge. Clerk: And what did you have inside? Lucy: My laptop, a blue notebook and my keys. "
        "Clerk: Did you see the driver's name? Lucy: No, I didn't, but the bus left from the university stop. Clerk: Let me check, Lucy. Oh, somebody brought in a green backpack at ten. Is this it? Lucy: Yes! Thank you so much.",
        [M("Where did Lucy lose her backpack?", ["on a bus", "at the market", "at university"], "on a bus"),
         M("What was on the backpack?", ["a yellow badge", "a red label", "her name"], "a yellow badge"),
         M("What did Lucy NOT have inside?", ["a camera", "a laptop", "her keys"], "a camera"),
         TF("Lucy saw the driver's name.", "False"), G("Somebody brought the backpack in at ___ o'clock.", ["ten", "10"])]),
    "a2-adverbs-manner": ("A quiet neighbour",
        "Radio presenter: Today's guest is Mr Evans, who lives in a block of flats. Mr Evans, your neighbours say you're very quiet. Mr Evans: I try to be. I walk slowly on the stairs and close the door carefully. "
        "Presenter: Do you play music? Mr Evans: Only softly, and never after nine. My neighbour Mia, though, plays the piano beautifully, so I don't mind listening. "
        "Presenter: Does anyone complain? Mr Evans: A man upstairs shouts angrily when the lift is broken, but he's friendly when he's calm. Presenter: Well, it sounds like a lovely building.",
        [M("How does Mr Evans close his door?", ["carefully", "loudly", "quickly"], "carefully"),
         M("How does Mia play the piano?", ["beautifully", "badly", "loudly"], "beautifully"),
         M("When does the man upstairs shout?", ["when the lift is broken", "when Mia plays", "late at night"], "when the lift is broken"),
         TF("Mr Evans plays music loudly after nine.", "False"), G("Mr Evans plays music only ___.", "softly")]),
    "a2-past-continuous": ("The power cut",
        "Ella: Tom, where were you at eight o'clock last night? I phoned three times. Tom: Sorry, Ella! I was watching the football at my friend's flat, and we were shouting at the TV. "
        "Ella: I was cooking dinner when the rain started, and then the lights went out. Tom: Oh no. What were you doing in the dark? Ella: I was holding a candle in one hand and stirring the soup with the other. "
        "My sister arrived while I was still looking for matches. Tom: Did the soup survive? Ella: Just about. It tasted a bit smoky!",
        [M("Why didn't Tom answer the phone?", ["He couldn't hear it over the shouting.", "His phone was broken.", "He was asleep."], "He couldn't hear it over the shouting."),
         M("What was Ella doing when the lights went out?", ["cooking", "watching TV", "reading"], "cooking"),
         M("What was Ella looking for when her sister arrived?", ["matches", "a torch", "her phone"], "matches"),
         TF("The soup was perfect.", "False"), G("Ella was holding a ___ in one hand.", "candle")]),
    "a2-past-simple-vs-continuous": ("The accident",
        "Police officer: Mr Hart, tell me what happened. Mr Hart: I was driving home on Green Street when a boy ran across the road. I stopped quickly, but the car behind me hit mine. "
        "Officer: What was the weather like? Mr Hart: It was raining hard, and the other driver was talking on his phone. Officer: How do you know? Mr Hart: I saw him through the mirror while I was waiting for the boy to cross. "
        "Nobody was hurt, and the boy was fine. Officer: Thank you. We'll contact the other driver, and you can collect your report on Friday.",
        [M("What was Mr Hart doing when the boy ran out?", ["driving home", "parking", "crossing the road"], "driving home"),
         M("What was the other driver doing?", ["talking on his phone", "reading a map", "eating"], "talking on his phone"),
         M("When can Mr Hart collect the report?", ["on Friday", "tomorrow", "next week"], "on Friday"),
         TF("Somebody was hurt in the accident.", "False"), G("It was ___ hard.", "raining")]),
    "a2-going-to": ("Moving house",
        "Agent: So, Mrs Clark, are you going to buy the flat on Park Road? Mrs Clark: We're going to make an offer this week. We're not going to pay the asking price, though. "
        "Agent: Are you going to live there yourselves? Mrs Clark: Yes. My husband is going to paint the kitchen, and my daughter is going to have the small room at the back. "
        "Agent: What are you going to do with your old flat? Mrs Clark: We're going to rent it to students. Agent: Good plan. The owners are going to leave on the first of March, so you can move in the following weekend.",
        [M("What is the family going to do this week?", ["make an offer", "paint the flat", "move in"], "make an offer"),
         M("Who is going to paint the kitchen?", ["Mrs Clark's husband", "Mrs Clark's daughter", "the owners"], "Mrs Clark's husband"),
         M("What will they do with their old flat?", ["rent it to students", "sell it", "give it away"], "rent it to students"),
         TF("They are going to pay the full asking price.", "False"), G("The owners are going to leave on the first of ___.", ["March", "march"])]),
    "a2-will-future": ("Booking a picnic",
        "Anna: Look at those clouds, Ben. I think it'll rain this afternoon. Ben: Maybe, but the forecast says it will be sunny tomorrow. Anna: Then let's have the picnic tomorrow. I'll bring the sandwiches. "
        "Ben: And I'll buy the drinks on my way, Anna. Anna: Mia won't be free until three, so we'll meet at the park gate at half past. Ben: I'm sure she'll say yes to the plan. "
        "Anna: I'll text her now. Ben: Good. And I promise I won't forget the blanket this time!",
        [M("When will they have the picnic?", ["tomorrow", "this afternoon", "on Sunday"], "tomorrow"),
         M("Who will bring the sandwiches?", ["Anna", "Ben", "Mia"], "Anna"),
         M("Where will they meet?", ["at the park gate", "at Mia's house", "at the station"], "at the park gate"),
         TF("Mia will be free before lunch.", "False"), G("Ben promises not to forget the ___.", "blanket")]),
    "a2-present-continuous-future": ("Arrangements for Saturday",
        "Kate: Are you free on Saturday, Leo? Leo: I'm meeting my cousin in the morning. We're buying a present for my grandmother. Kate: And in the afternoon? "
        "Leo: I'm playing basketball until three. After that I'm not doing anything. Kate: Good, because I'm having a small party at my flat. Dan and Priya are coming, and my sister is bringing a cake. "
        "Leo: What time does it start? Kate: Half past six. Leo: Great, Kate. I'm visiting my grandmother at five, so I'll be a little late.",
        [M("What is Leo doing in the morning?", ["buying a present", "playing basketball", "going to a party"], "buying a present"),
         M("Who is bringing the cake?", ["Kate's sister", "Priya", "Dan"], "Kate's sister"),
         M("What time does the party start?", ["6:30", "5:00", "3:00"], "6:30"),
         TF("Leo is playing basketball after three.", "False"), G("Leo is visiting his ___ at five.", "grandmother")]),
    "comparatives-superlatives": ("Choosing a phone",
        "Assistant: Can I help you? Customer: I'm looking for a new phone. Assistant: This one is the cheapest, but the battery is smaller. The blue one is more expensive and has a better camera. "
        "Customer: How much is it? Assistant: Eight hundred thousand tugrik. The black one is the most popular, and it's lighter than the blue one. Customer: Is it faster? "
        "Assistant: Not much faster, but the screen is bigger. Customer: Then I'll take the black one. Assistant: Good choice. It's also the easiest to use.",
        [M("Which phone has the better camera?", ["the blue one", "the black one", "the cheapest one"], "the blue one"),
         M("Which phone is the most popular?", ["the black one", "the blue one", "the cheapest one"], "the black one"),
         M("What does the customer decide to buy?", ["the black one", "the blue one", "the cheapest one"], "the black one"),
         TF("The blue phone costs eight hundred thousand tugrik.", "True"), G("The black phone has a bigger ___.", "screen")]),
    "a2-as-as-too-enough": ("The wrong size",
        "Shop assistant: How are the shoes? Girl: They're too small. My feet aren't as narrow as the old pair. Shop assistant: Let me bring the next size. Girl: Thanks. Are these the same price? "
        "Shop assistant: They're not as expensive as the leather ones, but they're just as comfortable. Girl: Hmm, they're not warm enough for winter, are they? "
        "Shop assistant: Not really. For snow you need the boots. They're too heavy for running, though. Girl: I'll take the lighter shoes and buy socks that are thick enough.",
        [M("What is wrong with the first shoes?", ["They are too small.", "They are too big.", "They are too old."], "They are too small."),
         M("How are the new shoes compared with the leather ones?", ["cheaper but equally comfortable", "more expensive", "less comfortable"], "cheaper but equally comfortable"),
         M("Why not buy the boots?", ["They are too heavy for running.", "They are too cold.", "They are too cheap."], "They are too heavy for running."),
         TF("The shoes are warm enough for winter.", "False"), G("The girl will buy ___ socks.", "thick")]),
    "a2-quantifiers": ("Planning a party",
        "Nina: How many people are coming to the party, Adam? Adam: About twenty, Nina. We don't have enough chairs, but there's plenty of space on the floor. Nina: How much food do we need? "
        "Adam: A lot. I've bought a few pizzas, but we need more drinks. There isn't much juice left. Nina: I'll get some lemonade and a little coffee. Adam: Is there any milk? "
        "Nina: There's none in the fridge, so I'll buy two bottles. We have too many cups but too few plates. Adam: I'll bring some from home.",
        [M("How many people are coming?", ["about twenty", "about ten", "about fifty"], "about twenty"),
         M("What is there not enough of?", ["chairs", "pizzas", "space"], "chairs"),
         M("What will Nina buy?", ["lemonade, coffee and milk", "only juice", "plates"], "lemonade, coffee and milk"),
         TF("There is a lot of juice left.", "False"), G("There are too many ___ but too few plates.", "cups")]),
    "a2-must-have-to": ("Rules at the gym",
        "Receptionist: Welcome to FitLife. Before you start, you must fill in this form. You have to show your ID, and you must wear clean sports shoes inside. "
        "New member: Do I have to book the equipment? Receptionist: No, but you mustn't use the heavy weights without a trainer. You don't have to pay for the towel, it's free. "
        "New member: What about my phone? Receptionist: You can use it in the café, but you mustn't take photos in the changing rooms. And you have to leave your bag in a locker. "
        "New member: Do I need a lock? Receptionist: We have some, but you have to return the key.",
        [M("What must members wear inside?", ["clean sports shoes", "a uniform", "a hat"], "clean sports shoes"),
         M("What don't members have to pay for?", ["the towel", "the locker", "the form"], "the towel"),
         M("Where must bags be left?", ["in a locker", "at reception", "in the café"], "in a locker"),
         TF("Photos are allowed in the changing rooms.", "False"), G("Members mustn't use the heavy weights without a ___.", "trainer")]),
    "a2-should": ("A visit to the doctor",
        "Doctor: So, Megan, what seems to be the problem? Megan: I have a terrible cold, and I can't sleep. Doctor: How long have you had it? Megan: Since Monday. Doctor: You should stay at home and drink a lot of water. "
        "Megan: Should I take any medicine? Doctor: You shouldn't take strong medicine. A vitamin tablet is enough, and you should rest for two days. Megan: Should I go to school tomorrow? "
        "Doctor: No, you shouldn't. And you ought to keep warm. Come back on Friday if you don't feel better.",
        [M("How long has Megan had the cold?", ["since Monday", "since Friday", "for a month"], "since Monday"),
         M("What medicine does the doctor suggest?", ["a vitamin tablet", "strong medicine", "none at all"], "a vitamin tablet"),
         M("When should Megan come back?", ["on Friday, if she is not better", "tomorrow", "next month"], "on Friday, if she is not better"),
         TF("Megan should go to school tomorrow.", "False"), G("The doctor says she should drink a lot of ___.", "water")]),
    "a2-indefinite-possessive-pronouns": ("Whose is this?",
        "Teacher: Someone left a bag in the classroom. Is it yours, Tom? Tom: No, mine is here. Maybe it's hers. Girl: No, mine is red, and this one is blue. Teacher: Is anybody missing something? "
        "Girl: Nobody here, I think. Ask the other class. Tom: Wait, there's a name inside. Teacher: What does it say? Tom: It says Peter. Teacher: Peter is in room five. Everything inside belongs to him: the book, the pencils and the lunch box. "
        "Tom: I'll take it to him. Teacher: Thanks. Nothing is more annoying than losing your lunch!",
        [M("Whose bag is it?", ["Peter's", "Tom's", "the teacher's"], "Peter's"),
         M("What colour is the girl's bag?", ["red", "blue", "green"], "red"),
         M("Where is Peter?", ["in room five", "in the canteen", "at home"], "in room five"),
         TF("Nobody in the room owns the blue bag.", "True"), G("Tom will take the bag to ___.", "Peter")]),
    "a2-defining-relative-clauses": ("My new neighbours",
        "Emma: Do you know the woman who lives next door, Jack? Jack: The one who has a tiny white dog, Emma? Yes, she's the teacher that works at the primary school. "
        "Emma: And the man who drives the red van is her brother. They're the people who moved in last month. Jack: Have you tried the cake which she made? Emma: Yes! "
        "It was the best cake that I've ever eaten. Jack: She's also the person whose garden won a prize. Emma: Really? That's the garden where we watch the sunset!",
        [M("Who is the woman next door?", ["a primary school teacher", "a doctor", "a student"], "a primary school teacher"),
         M("Who drives the red van?", ["her brother", "Jack", "Emma"], "her brother"),
         M("What won a prize?", ["her garden", "her cake", "her dog"], "her garden"),
         TF("The neighbours moved in last year.", "False"), G("The woman has a tiny white ___.", "dog")]),
    "a2-first-conditional": ("If it rains...",
        "Teacher: What will you do at the weekend, Sara? Sara: If the weather is good, I'll go hiking with my brother. Teacher: And if it rains? Sara: If it rains, we'll stay at home and play board games. "
        "Teacher: Sounds fun. Will your brother cook? Sara: If he has time, he'll make soup. If he's busy, we'll order a pizza. Teacher: What if the electricity goes off? "
        "Sara: Then we'll light candles and tell stories. Teacher: I'll expect a good one on Monday!",
        [M("What will Sara do if it is sunny?", ["go hiking", "play board games", "cook soup"], "go hiking"),
         M("What will they do if her brother is busy?", ["order a pizza", "make soup", "stay hungry"], "order a pizza"),
         M("What will they do if the electricity goes off?", ["tell stories by candlelight", "go out", "sleep"], "tell stories by candlelight"),
         TF("Sara will tell her teacher a story on Monday.", "True"), G("If it rains, they will stay at ___.", "home")]),
    "a2-present-perfect-experience": ("Have you ever...?",
        "Laura: Have you ever been to Japan, Mark? Mark: No, I haven't, but I've been to Korea twice. Laura: Have you ever tried kimchi? Mark: Yes, I loved it! I've never eaten sushi, though. "
        "Laura: I've eaten it many times. I've also climbed Mount Fuji. Mark: Wow, Laura! I've never climbed a mountain. Laura: You should come with me next summer. Mark: I'd love to, but I've broken my leg once, so I'm a bit careful.",
        [M("How many times has Mark been to Korea?", ["twice", "once", "never"], "twice"),
         M("What has Mark never eaten?", ["sushi", "kimchi", "rice"], "sushi"),
         M("What has Mark done once?", ["broken his leg", "climbed a mountain", "visited Japan"], "broken his leg"),
         TF("Laura has climbed Mount Fuji.", "True"), G("Laura invites Mark to come next ___.", "summer")]),
    "a2-present-perfect-for-since": ("An old friendship",
        "Presenter: Today we meet two friends. Rose, how long have you known Helen? Rose: We've known each other since 2012. Helen: Yes, since our first day at university. "
        "Presenter: Have you lived in the same city all this time? Helen: Rose has lived in Bristol for ten years, but I've lived in London since March. Rose: We haven't seen each other for six months. "
        "Presenter: Do you work together? Helen: We've worked for the same company for two years, but in different cities. Rose: And we've talked on the phone every Sunday since I moved.",
        [M("How long have they known each other?", ["since 2012", "for two years", "since March"], "since 2012"),
         M("How long has Rose lived in Bristol?", ["for ten years", "since March", "for six months"], "for ten years"),
         M("How often do they talk on the phone?", ["every Sunday", "every day", "once a month"], "every Sunday"),
         TF("They saw each other last week.", "False"), G("Helen has lived in London since ___.", ["March", "march"])]),
    "a2-passives": ("A museum guide",
        "Guide: Welcome to the National Museum. This building was built in 1920 and was used as a school for many years. Visitor: When was it opened as a museum? Guide: In 1968. "
        "The old dinosaur skeletons were found in the Gobi Desert, and they are shown on the first floor. Visitor: Are photos allowed? Guide: Yes, but flash isn't allowed. "
        "Tickets are sold at the entrance, and a free map is given to every visitor. The museum is closed on Mondays and is cleaned every night.",
        [M("What was the building first used as?", ["a school", "a hospital", "a hotel"], "a school"),
         M("Where were the skeletons found?", ["in the Gobi Desert", "in a museum", "in a school"], "in the Gobi Desert"),
         M("What is NOT allowed?", ["flash photos", "all photos", "maps"], "flash photos"),
         TF("The museum is closed on Mondays.", "True"), G("A free ___ is given to every visitor.", "map")]),
    "a2-past-perfect": ("The lost wallet",
        "Ryan: You look worried, Mia. Mia: I've lost my wallet! When I got to the shop, I realised I had left it at home. Ryan: Are you sure? Mia: No, Ryan. I had checked my bag before I left, but I hadn't looked in my coat. "
        "Ryan: Had you paid for the bus with it? Mia: No, I'd bought a ticket the day before. Ryan: Then it must be at home. Mia: By the time I found it, the shop had closed! Ryan: Never mind. Tomorrow I'll go with you.",
        [M("Where did Mia think she had left her wallet?", ["at home", "on the bus", "in the shop"], "at home"),
         M("What hadn't she checked?", ["her coat", "her bag", "the shop"], "her coat"),
         M("What had happened when she found it?", ["The shop had closed.", "Ryan had left.", "It had rained."], "The shop had closed."),
         TF("She had bought the bus ticket on the same day.", "False"), G("Ryan will go with her ___.", "tomorrow")]),
    "a2-verb-patterns": ("Plans for the holiday",
        "Mia: I'd like to visit Italy this summer, Dan. Dan: Me too, Mia. I enjoy travelling by train, but I can't afford to fly. Mia: I want to see Rome, and I hope to learn some Italian. "
        "Dan: I've decided to start lessons too. I don't mind studying in the evening. Mia: I'm looking forward to eating real pasta! Dan: I avoid eating too much, but I promise to try everything once. "
        "Mia: Let's keep saving money. Dan: Yes, we need to book by May.",
        [M("How does Dan prefer to travel?", ["by train", "by plane", "by car"], "by train"),
         M("What has Dan decided to do?", ["start Italian lessons", "fly to Rome", "avoid pasta"], "start Italian lessons"),
         M("When do they need to book?", ["by May", "by June", "tomorrow"], "by May"),
         TF("Dan can afford to fly.", "False"), G("Mia hopes to learn some ___.", "Italian")]),
    "a2-second-conditional": ("What would you do?",
        "Ann: If you won a million dollars, what would you do, Tom? Tom: I'd buy a small farm and keep horses. Ann: Really? I'd travel round the world. Tom: Would you stay in hotels, Ann? "
        "Ann: No, I'd stay with local families, and I would learn their languages. Tom: If I were you, I'd start with Spanish. Ann: If I had more time, I'd learn three. Tom: And what would you do with the rest? "
        "Ann: I'd give half to a school.",
        [M("What would Tom buy?", ["a farm", "a hotel", "a boat"], "a farm"),
         M("Where would Ann stay?", ["with local families", "in hotels", "in a tent"], "with local families"),
         M("What would Ann do with half the money?", ["give it to a school", "buy a house", "save it"], "give it to a school"),
         TF("Tom would travel around the world.", "False"), G("Tom would keep ___ on the farm.", "horses")]),
}
