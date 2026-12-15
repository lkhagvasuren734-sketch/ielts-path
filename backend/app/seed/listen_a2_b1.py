"""Extra listening lessons for A2 and B1 units (own content). slug -> (title, script, questions)."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

LISTEN = {
    # ---------------- A2 ----------------
    "a2-past-continuous": ("What were you doing?",
        "Ella: Tom, where were you at eight o'clock last night? Tom: I was watching a football match at my friend's flat. Ella: Really? I phoned you three times. "
        "Tom: Sorry. We were shouting at the TV, so I didn't hear my phone. Ella: I was cooking dinner when it started to rain, and the power went off. "
        "Tom: Oh no! What did you do? Ella: I was holding a candle and still cooking when my sister arrived.",
        [M("What was Tom doing at eight o'clock?", ["watching football", "cooking dinner", "sleeping"], "watching football"),
         M("Why didn't Tom hear the phone?", ["He was shouting at the TV.", "It was broken.", "He was outside."], "He was shouting at the TV."),
         M("What happened while Ella was cooking?", ["The power went off.", "Her sister phoned.", "She burned the dinner."], "The power went off."),
         TF("Ella phoned Tom once.", "False"), G("Ella was holding a ___ when her sister arrived.", "candle")]),
    "a2-will-future": ("Predictions and promises",
        "Anna: Look at the sky, Ben. I think it will rain this afternoon. Ben: Maybe. The forecast says it will be sunny tomorrow. Anna: Then I'll have the picnic tomorrow. "
        "Ben: Good idea. I'll bring the sandwiches. Anna: Thanks! And I'll ask Mia to bring some juice. Ben: I'm sure she'll say yes. She never forgets. "
        "Anna: Great. I'll send everyone a message now.",
        [M("What does Anna think will happen this afternoon?", ["It will rain.", "It will be sunny.", "It will snow."], "It will rain."),
         M("When will they have the picnic?", ["tomorrow", "this afternoon", "on Sunday"], "tomorrow"),
         M("What will Ben bring?", ["sandwiches", "juice", "cake"], "sandwiches"),
         TF("Mia often forgets things.", "False"), G("Anna will send everyone a ___.", "message")]),
    "a2-present-perfect-experience": ("Have you ever...?",
        "Laura: Have you ever been to Japan, Mark? Mark: No, I haven't, but I've been to Korea twice. Laura: Really? Have you ever tried kimchi? "
        "Mark: Yes, I have. I loved it! I've never eaten sushi, though. Laura: I've eaten it many times. I've also climbed Mount Fuji. "
        "Mark: Wow! I've never climbed a mountain. Laura: You should come with me next summer.",
        [M("How many times has Mark been to Korea?", ["twice", "once", "never"], "twice"),
         M("Which food has Mark never eaten?", ["sushi", "kimchi", "rice"], "sushi"),
         M("What has Laura done?", ["climbed Mount Fuji", "lived in Korea", "visited Mark"], "climbed Mount Fuji"),
         TF("Mark has been to Japan.", "False"), G("Laura says Mark should come with her next ___.", "summer")]),
    "a2-first-conditional": ("If it rains...",
        "Teacher: What will you do at the weekend, Sara? Sara: If the weather is good, I'll go hiking with my brother. Teacher: And if it rains? "
        "Sara: If it rains, we'll stay at home and play board games. Teacher: Sounds fun. Will your brother cook? Sara: If he has time, he'll make soup. "
        "If he's busy, we'll order a pizza.",
        [M("What will Sara do if the weather is good?", ["go hiking", "play board games", "order a pizza"], "go hiking"),
         M("What will they do if it rains?", ["stay at home", "go to the cinema", "visit friends"], "stay at home"),
         M("When will her brother make soup?", ["if he has time", "if it rains", "if Sara asks"], "if he has time"),
         TF("They will order a pizza if her brother is busy.", "True"), G("If it rains, they will play board ___.", "games")]),
    "a2-should": ("Giving advice",
        "Girl: I have a terrible cold, Mr Hart. What should I do? Doctor: You should stay at home and drink a lot of water. Girl: Should I take any medicine? "
        "Doctor: You shouldn't take strong medicine. You should take a vitamin tablet and sleep for ten hours. Girl: Should I go to school tomorrow? "
        "Doctor: No, you shouldn't. You should rest for two days.",
        [M("What should the girl drink?", ["a lot of water", "hot coffee", "orange juice"], "a lot of water"),
         M("How long should she sleep?", ["ten hours", "five hours", "two hours"], "ten hours"),
         M("Should she go to school tomorrow?", ["No, she shouldn't.", "Yes, she should.", "Only in the morning."], "No, she shouldn't."),
         TF("The doctor says she should take strong medicine.", "False"), G("She should rest for two ___.", "days")]),
    # ---------------- B1 ----------------
    "b1-present-perfect-vs-past-simple": ("A new job",
        "Anna: Hi Ryan! Have you started your new job yet? Ryan: Yes, I started last Monday. I've already met most of my colleagues. Anna: How was your first day? "
        "Ryan: Tiring! I arrived at eight, but my manager wasn't there until ten. Anna: Have you had any training? Ryan: I've had two sessions so far, and I've learned the computer system. "
        "Anna: Have you been to the canteen? Ryan: Not yet. I've brought sandwiches every day because I haven't found the time.",
        [M("When did Ryan start his job?", ["last Monday", "yesterday", "this morning"], "last Monday"),
         M("What has Ryan learned?", ["the computer system", "a new language", "how to drive"], "the computer system"),
         M("Why was the first day tiring?", ["He waited for his manager.", "He worked all night.", "He got lost."], "He waited for his manager."),
         TF("Ryan has already visited the canteen.", "False"), G("Ryan has had two training ___ so far.", "sessions")]),
    "b1-present-perfect-continuous": ("Waiting for the bus",
        "Helen: Sorry I'm late, Paul. I've been waiting for a bus for forty minutes. Paul: Really? I've been calling you all morning. Helen: My phone has been charging at home. "
        "Paul: And I've been studying for the exam since six. Helen: Have you been working all night? Paul: Not all night, but I've been getting up very early this week. "
        "Helen: You look tired. Let's get a coffee. Paul: Good idea. It's been raining all day, so a warm drink is perfect.",
        [M("How long has Helen been waiting for the bus?", ["forty minutes", "four hours", "all morning"], "forty minutes"),
         M("Why didn't Helen answer the phone?", ["It was charging at home.", "It was broken.", "She was asleep."], "It was charging at home."),
         M("What has Paul been doing since six?", ["studying for an exam", "waiting for a bus", "cooking"], "studying for an exam"),
         TF("Paul has been working all night.", "False"), G("It has been ___ all day.", "raining")]),
    "b1-used-to": ("When I was a child",
        "Interviewer: Mr Clark, what was life like when you were a child? Mr Clark: We used to live in a small village without electricity. "
        "Interviewer: Did you use to go to school? Mr Clark: Yes, I used to walk six kilometres every day. We didn't use to have a car. "
        "Interviewer: What did you use to do at weekends? Mr Clark: I used to help my father with the horses. Now I live in the city, and I'm used to the noise.",
        [M("Where did Mr Clark use to live?", ["in a small village", "in a big city", "on a farm abroad"], "in a small village"),
         M("How did he get to school?", ["He walked.", "He took a bus.", "He rode a horse."], "He walked."),
         M("What did he do at weekends?", ["helped his father with the horses", "played football", "went fishing"], "helped his father with the horses"),
         TF("His family had a car when he was a child.", "False"), G("Mr Clark walked six ___ every day.", ["kilometres", "kilometers", "km"])]),
    "b1-future-forms-review": ("Making arrangements",
        "Kate: Are you free on Saturday, Leo? Leo: I'm meeting my cousin in the morning. We're going to buy a birthday present for my grandmother. "
        "Kate: And in the afternoon? Leo: I haven't decided yet. I might go to the gym. Kate: The match starts at four. Shall I get tickets? "
        "Leo: Yes, please. I'll pay you back tomorrow. Kate: No problem. The train leaves at half past two, so we'll meet at the station.",
        [M("What is Leo doing in the morning?", ["meeting his cousin", "going to the gym", "watching a match"], "meeting his cousin"),
         M("What time does the match start?", ["4:00", "2:30", "10:00"], "4:00"),
         M("Where will they meet?", ["at the station", "at the gym", "at the stadium"], "at the station"),
         TF("Leo has already decided about the afternoon.", "False"), G("The present is for Leo's ___.", "grandmother")]),
    "b1-passive-present-past": ("The history of a bridge",
        "Guide: Welcome to the Old Bridge. It was built in 1890 by a local company. Tourist: Is it still used today? Guide: Yes, about two thousand people cross it every day. "
        "It was damaged in a storm in 1965, and it was repaired two years later. Tourist: Are tickets sold here? Guide: No, the bridge is free. "
        "But souvenirs are sold in the small shop, and a free map is given to every visitor.",
        [M("When was the bridge built?", ["1890", "1965", "1967"], "1890"),
         M("What happened in 1965?", ["It was damaged in a storm.", "It was closed.", "It was sold."], "It was damaged in a storm."),
         M("What is given to every visitor?", ["a free map", "a ticket", "a souvenir"], "a free map"),
         TF("Tickets for the bridge are sold at the shop.", "False"), G("The bridge was repaired two ___ later.", "years")]),
    "b1-reported-statements": ("What did she say?",
        "Mum: What did your teacher say at the meeting, Dan? Dan: She said I was working hard. She told me that my English had improved. Mum: Did she say anything about maths? "
        "Dan: She said I needed more practice, and she told me I should do extra homework. Mum: Did she mention the trip? "
        "Dan: Yes. She said the trip would be in June, and she told us we could bring a camera.",
        [M("What did the teacher say about Dan's work?", ["He was working hard.", "He was lazy.", "He was late."], "He was working hard."),
         M("What does Dan need more practice in?", ["maths", "English", "history"], "maths"),
         M("When will the trip be?", ["in June", "in May", "in July"], "in June"),
         TF("The teacher said they could not bring a camera.", "False"), G("The teacher told Dan to do extra ___.", "homework")]),
}
