"""B1 listening lessons, one per grammar unit (own content). slug -> (title, script, questions).
Longer than A2, with a change of mind or a correction in most recordings so the answer is not the first thing said."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

LISTEN = {
    "present-perfect": ("A job interview",
        "Interviewer: Good morning, Anna. Thank you for coming. Have you worked in a hotel before? Anna: Yes. I've been a receptionist at the Grand Hotel for three years, and before that I worked as a waitress. "
        "Interviewer: Have you ever managed a team? Anna: Not officially, but I've trained six new colleagues, and I've organised the staff rota since January. Interviewer: Have you dealt with difficult guests? "
        "Anna: Plenty of times. Last month a guest hadn't received his booking, so I upgraded him to a suite. He has sent us a thank-you card since then. Interviewer: Impressive. And have you used our booking system? "
        "Anna: I haven't used that exact one, but I've learned two others quickly. Interviewer: Good. We'll let you know by Friday.",
        [M("How long has Anna been a receptionist?", ["three years", "six years", "since January"], "three years"),
         M("What has Anna done since January?", ["organised the staff rota", "managed a team officially", "trained as a waitress"], "organised the staff rota"),
         M("How did Anna solve the guest's problem?", ["She upgraded him to a suite.", "She refunded him.", "She sent him to another hotel."], "She upgraded him to a suite."),
         TF("Anna has used the hotel's booking system before.", "False"), G("The interviewer will contact Anna by ___.", ["Friday", "friday"])]),
    "b1-present-perfect-vs-past-simple": ("A new job",
        "Anna: Hi Ryan! Have you started your new job yet? Ryan: Yes, I started last Monday, so I've already met most of my colleagues. Anna: How was your first day? "
        "Ryan: Tiring. I arrived at eight, but my manager didn't turn up until ten. Anna: Have you had any training? Ryan: I've had two sessions so far, and I learned the computer system yesterday. "
        "Anna: And have you tried the canteen? Ryan: Not yet. I've brought sandwiches every day because I haven't found the time. But I did meet the director on Tuesday, and she invited me to lunch next week.",
        [M("When did Ryan start his job?", ["last Monday", "yesterday", "this morning"], "last Monday"),
         M("Why was the first day tiring?", ["His manager arrived late.", "He worked all night.", "He got lost."], "His manager arrived late."),
         M("When did Ryan learn the computer system?", ["yesterday", "on Tuesday", "last month"], "yesterday"),
         TF("Ryan has already eaten in the canteen.", "False"), G("The director invited him to ___ next week.", "lunch")]),
    "b1-present-perfect-continuous": ("Waiting for the bus",
        "Helen: Sorry I'm late, Paul. I've been waiting for a bus for forty minutes. Paul: Helen, I've been calling you all morning. Helen: My phone has been charging at home. "
        "And you? You look exhausted. Paul: I've been studying for the exam since six. Helen: Have you been working all night? Paul: Not all night, but I've been getting up very early this week, and I've been drinking far too much coffee. "
        "Helen: Let's get a decent breakfast. It's been raining all day, so somewhere warm would be nice. Paul: There's a new café round the corner. Helen: Has it been open long? Paul: Only since last week.",
        [M("How long has Helen been waiting for the bus?", ["forty minutes", "four hours", "since six"], "forty minutes"),
         M("Why didn't Helen answer her phone?", ["It was charging at home.", "It was broken.", "She was asleep."], "It was charging at home."),
         M("What has Paul been doing since six?", ["studying", "working all night", "waiting for a bus"], "studying"),
         TF("The café has been open for a year.", "False"), G("Paul has been drinking too much ___.", "coffee")]),
    "b1-past-perfect": ("The cancelled flight",
        "Agent: I'm sorry, Mr Lee, but your flight has been cancelled. Mr Lee: But I had checked in online before I left home! Agent: By the time you arrived, the airline had already announced the problem. "
        "The plane hadn't left the other airport because of fog. Mr Lee: So I'd just got through security when I heard the announcement? Agent: Exactly. We'd already moved most passengers to tomorrow's flight, but there's one seat left. "
        "Mr Lee: After I had booked the hotel, I paid for the airport taxi too. Agent: Keep your receipts, and the airline will refund you. Mr Lee: Thank you. I'll take the seat.",
        [M("Why was the flight cancelled?", ["The plane hadn't left the other airport because of fog.", "There was a strike.", "The pilot was ill."], "The plane hadn't left the other airport because of fog."),
         M("What had Mr Lee done before leaving home?", ["checked in online", "paid for the taxi", "called the agent"], "checked in online"),
         M("What should he keep?", ["his receipts", "his boarding pass", "the hotel key"], "his receipts"),
         TF("Mr Lee refuses the last seat.", "False"), G("The airline will ___ his costs.", ["refund", "pay"])]),
    "b1-used-to": ("When I was a child",
        "Interviewer: Mr Clark, what was life like when you were a boy? Mr Clark: We used to live in a small village with no electricity. In winter we used to study by candlelight. "
        "Interviewer: Did you use to go to school every day? Mr Clark: Yes, I used to walk six kilometres each way, and we didn't use to have a car. Interviewer: What did you do at weekends? "
        "Mr Clark: I used to help my father with the horses. I'm not used to the noise in the city even now. Interviewer: Do you miss the village? Mr Clark: Of course, though I'm getting used to the comfortable chair!",
        [M("How did the family study in winter?", ["by candlelight", "by electric light", "at school"], "by candlelight"),
         M("How far did he walk to school?", ["six kilometres each way", "six kilometres in total", "sixty kilometres"], "six kilometres each way"),
         M("What does Mr Clark say about the city?", ["He still isn't used to the noise.", "He loves the noise.", "He never goes there."], "He still isn't used to the noise."),
         TF("His family had a car.", "False"), G("He used to help his father with the ___.", "horses")]),
    "b1-state-activity-verbs": ("At the market",
        "Seller: Good morning! Do you like fresh bread? Customer: I love it, but I don't know which loaf to choose. Seller: This one smells wonderful, and it tastes even better. "
        "Customer: How much does it cost? Seller: Two thousand. I'm weighing it now. Customer: Actually, I'm thinking of buying two, because my cousins are coming. "
        "Seller: Are they staying long? Customer: They have a flat in the city, but they're visiting for the week. Seller: Then you need the big loaf. It belongs to the bakery's special offer: three for five thousand.",
        [M("How much is one loaf?", ["two thousand", "five thousand", "three thousand"], "two thousand"),
         M("Why does the customer want two loaves?", ["Her cousins are visiting.", "She is hungry.", "It is a special day."], "Her cousins are visiting."),
         M("What is the special offer?", ["three loaves for five thousand", "two loaves for two thousand", "a free loaf"], "three loaves for five thousand"),
         TF("The customer doesn't like fresh bread.", "False"), G("The seller is ___ the bread now.", "weighing")]),
    "b1-articles-pronouns-reflexive": ("A cooking class",
        "Chef: Welcome to the class. Please introduce yourselves. Lena: I'm Lena, and this is my first time in a kitchen like this. Chef: Don't worry. Each of you will make a meal by yourself, "
        "and we'll help only if you ask. Take an apron from the hook and an onion from the basket. Lena: Ouch! I've cut myself. Chef: It's only a small cut. Wash it under the tap. "
        "The onions are for the soup, and the carrots are for the salad. Lena: Can we eat it afterwards? Chef: Of course. And we enjoy ourselves best when we taste everything.",
        [M("What does Lena do by accident?", ["She cuts herself.", "She burns the soup.", "She drops a plate."], "She cuts herself."),
         M("What are the onions for?", ["the soup", "the salad", "the dessert"], "the soup"),
         M("When will the students eat?", ["afterwards", "before cooking", "tomorrow"], "afterwards"),
         TF("The chef will make the meals for everyone.", "False"), G("Lena should wash the cut under the ___.", "tap")]),
    "b1-so-such": ("A disappointing holiday",
        "Friend: How was your trip to the coast, Nina? Nina: Honestly, it was such a disappointment. The hotel was so noisy that I couldn't sleep, and the beach was so crowded we hardly found a space. "
        "Friend: Oh no. Wasn't the weather good? Nina: It was such a hot week that we stayed in the shade all day. And the restaurant was so expensive that we cooked in the room. "
        "Friend: Was anything good? Nina: The sunsets were so beautiful that I took a hundred photos, and the staff were such nice people. Next time we'll go to the mountains.",
        [M("Why couldn't Nina sleep?", ["The hotel was so noisy.", "It was too hot.", "She was ill."], "The hotel was so noisy."),
         M("Why did they cook in the room?", ["The restaurant was so expensive.", "The restaurant was closed.", "They had no money."], "The restaurant was so expensive."),
         M("What was good about the trip?", ["the sunsets and the staff", "the food", "the beach"], "the sunsets and the staff"),
         TF("Nina wants to go to the coast again.", "False"), G("Next time they'll go to the ___.", "mountains")]),
    "b1-past-ability-permission-obligation": ("When I was at school",
        "Man: When I was a boy, I could swim before I could ride a bike. Woman: And could you read well? Man: Not really. I couldn't read until I was eight. "
        "At school we had to wear a uniform, and we weren't allowed to use phones. Woman: We were allowed to wear our own clothes on Fridays. Man: Lucky you! We had to stay behind if we were late, "
        "and we didn't have to do homework at weekends, which was the best rule. Woman: I was able to join the chess club, and I could stay until six.",
        [M("What could the man do early?", ["swim", "read", "ride a bike"], "swim"),
         M("When couldn't the man read?", ["until he was eight", "until he was twelve", "at all"], "until he was eight"),
         M("What was the best rule at his school?", ["no homework at weekends", "free uniform", "later start"], "no homework at weekends"),
         TF("The woman had to wear a uniform on Fridays.", "False"), G("The woman could stay at the chess club until ___.", ["six", "6"])]),
    "b1-future-continuous": ("Next week's plans",
        "Boss: Priya, will you be using the meeting room on Thursday? Priya: Yes, I'll be interviewing candidates from nine until noon. Boss: And this time next week? "
        "Priya: I'll be flying to Berlin, so I won't be answering emails. Boss: Then Tom will be covering for you. Priya: He'll be sitting at my desk, and I'll be giving the presentation at the conference. "
        "Boss: Will you be staying in the city centre? Priya: No, I'll be staying near the airport, because the conference will be starting early. Boss: Fine. I'll be waiting for your report.",
        [M("What will Priya be doing on Thursday morning?", ["interviewing candidates", "flying", "giving a presentation"], "interviewing candidates"),
         M("Who will be covering for Priya?", ["Tom", "the boss", "a candidate"], "Tom"),
         M("Where will Priya be staying?", ["near the airport", "in the city centre", "at home"], "near the airport"),
         TF("Priya will be answering emails in Berlin.", "False"), G("Priya will be giving a ___ at the conference.", "presentation")]),
    "b1-future-forms-review": ("Making arrangements",
        "Kate: Are you free on Saturday, Leo? Leo: I'm meeting my cousin in the morning. We're going to buy a birthday present for my grandmother. Kate: And in the afternoon? "
        "Leo: I haven't decided yet. I might go to the gym. Kate: The match starts at four. Shall I get tickets? Leo: Yes, please. I'll pay you back tomorrow. "
        "Kate: No problem, Leo. The train leaves at half past two, so we'll meet at the station. Leo: Will it be crowded, Kate? Kate: Probably, so we'll take a book. Leo: I think I'll bring a snack too.",
        [M("What is Leo doing in the morning?", ["meeting his cousin", "going to the gym", "watching a match"], "meeting his cousin"),
         M("What time does the train leave?", ["2:30", "4:00", "10:00"], "2:30"),
         M("What might Leo do in the afternoon?", ["go to the gym", "visit his grandmother", "buy a ticket"], "go to the gym"),
         TF("Kate thinks the train will be empty.", "False"), G("Leo will pay her back ___.", "tomorrow")]),
    "conditionals": ("Weekend plans",
        "Mia: What are you doing on Sunday, Noah? Noah: If the weather's good, I'll go to Windermere with some friends. If it rains, I'll stay in and finish my project. "
        "Mia: And if you finish it early? Noah: If I finish early, I'll cook dinner for everyone. If I could choose, I'd spend a whole month there. Mia: What if you lost your job? "
        "Noah: If I lost my job, I'd probably be sad, but I'd look for something outdoors. Mia: Unless you win the lottery! Noah: Even then I'd stay in the same city. If I had the money, I'd buy a boat for the lake.",
        [M("What will Noah do if it rains?", ["finish his project", "go to Windermere", "cook dinner"], "finish his project"),
         M("What would Noah do if he could choose?", ["spend a month at the lake", "move abroad", "buy a flat"], "spend a month at the lake"),
         M("What would he buy with the money?", ["a boat", "a house", "a car"], "a boat"),
         TF("Noah would leave the city if he won the lottery.", "False"), G("If he finishes early, he will ___ dinner.", "cook")]),
    "b1-passive-present-past": ("The history of a bridge",
        "Guide: Welcome to the Old Bridge. It was built in 1890 by a local company, and it is still used by about two thousand people every day. Tourist: Was it damaged in the war? "
        "Guide: No, but it was damaged in a storm in 1965, and it was repaired two years later. Tourist: Are tickets sold here? Guide: No, crossing is free. But souvenirs are sold in the little shop, "
        "and a free map is given to every visitor. The bridge is lit up at night, and it's painted every five years. Tourist: When is it going to be painted next? Guide: This autumn.",
        [M("When was the bridge built?", ["1890", "1965", "1967"], "1890"),
         M("Why was it repaired?", ["It was damaged in a storm.", "It was damaged in a war.", "It was old."], "It was damaged in a storm."),
         M("How often is it painted?", ["every five years", "every year", "every ten years"], "every five years"),
         TF("Tickets are sold at the bridge.", "False"), G("The bridge will be painted again this ___.", ["autumn", "fall"])]),
    "b1-reported-statements": ("Parents' evening",
        "Mum: What did your teacher say, Dan? Dan: Mrs Stone said I was working hard, and she told me my English had improved. Mum: Did she say anything about maths? "
        "Dan: She said I needed more practice. She told me I should do extra homework, and she explained that the exam would be in June. Mum: Did she mention the trip? "
        "Dan: Yes, she said we could bring a camera, but she told us not to bring phones. Mum: Fair enough. Dan: She also said she would send a letter to you next week.",
        [M("What did the teacher say about Dan's work?", ["He was working hard.", "He was lazy.", "He was late."], "He was working hard."),
         M("When will the exam be?", ["in June", "in May", "next week"], "in June"),
         M("What did the teacher tell them not to bring on the trip?", ["phones", "cameras", "food"], "phones"),
         TF("The teacher said she would send a letter next week.", "True"), G("Dan's English has ___.", "improved")]),
    "b1-indirect-questions": ("At the information desk",
        "Tourist: Excuse me, could you tell me where the post office is? Clerk: It's opposite the bank, on the corner. Tourist: Do you know what time it closes? Clerk: I think it closes at five, but I'm not sure. "
        "Let me check. Yes, five thirty on weekdays. Tourist: Could you tell me how much a stamp costs to Canada? Clerk: I don't know exactly. Ask at the counter. "
        "Tourist: Can you tell me whether there's a cash machine nearby? Clerk: There's one next to the café. Tourist: Do you know if the café is open on Sundays? Clerk: I've no idea. Sorry.",
        [M("Where is the post office?", ["opposite the bank", "next to the café", "behind the station"], "opposite the bank"),
         M("What time does it close on weekdays?", ["5:30", "5:00", "6:30"], "5:30"),
         M("Where is the cash machine?", ["next to the café", "inside the bank", "at the post office"], "next to the café"),
         TF("The clerk knows if the café is open on Sundays.", "False"), G("The tourist wants to send a stamp to ___.", ["Canada", "canada"])]),
    "b1-question-tags": ("Checking the plan",
        "Alex: It's a lovely day, isn't it, Zoe? Zoe: Yes, and you aren't working today, are you, Alex? Alex: No, I'm free. You've got the tickets, haven't you? Zoe: Of course. You didn't forget your passport, did you? "
        "Alex: I'm certain I put it in my bag. It's in here somewhere. Zoe: Let's check, shall we? Alex: Here it is. Phew! The flight leaves at six, doesn't it? Zoe: Seven, actually. Alex: Then we have plenty of time, haven't we? Zoe: Yes, but let's go early anyway.",
        [M("What time does the flight leave?", ["7:00", "6:00", "5:00"], "7:00"),
         M("What was Alex worried about?", ["his passport", "the tickets", "the weather"], "his passport"),
         M("What does Zoe suggest at the end?", ["leaving early", "staying home", "calling a taxi"], "leaving early"),
         TF("Alex is working today.", "False"), G("Zoe has the ___.", "tickets")]),
    "b1-relative-clauses": ("Describing a flatmate",
        "Mia: So, tell me about your new flatmate, Sam. Sam: He's the guy who plays the guitar in the evenings. He's the one whose brother works at the radio station. "
        "Mia: Is he the person that you met at the party? Sam: No, that was Ben, who lives upstairs. My flatmate is a student who studies architecture. Mia: Does he cook? "
        "Sam: He makes soup which tastes amazing, though he forgets to wash the pans, which is annoying. Mia: That's the kitchen where I'd leave a note! Sam: I did, which helped for a week.",
        [M("What does Sam's flatmate do in the evenings?", ["plays the guitar", "cooks soup", "studies late"], "plays the guitar"),
         M("Where does his brother work?", ["at a radio station", "at a bank", "at a university"], "at a radio station"),
         M("What annoys Sam?", ["His flatmate forgets to wash the pans.", "His flatmate plays loud music.", "His flatmate cooks at night."], "His flatmate forgets to wash the pans."),
         TF("Sam met his flatmate at the party.", "False"), G("His flatmate studies ___.", "architecture")]),
    "b1-gerunds-infinitives": ("New Year decisions",
        "Presenter: Today we ask listeners about their New Year decisions. Our first caller is Dina. Dina: I've decided to stop eating sweets, and I want to start running. "
        "Presenter: Do you enjoy running? Dina: Not yet, but I'm hoping to enjoy it. My doctor suggested trying swimming first. Presenter: Our next caller is Boris. Boris: I'd like to learn the piano, "
        "so I've started taking lessons. I can't stand practising, but I love playing. Presenter: Don't give up! Dina, could you let us know how it goes? Dina: I promise to call in March.",
        [M("What has Dina decided to stop?", ["eating sweets", "running", "swimming"], "eating sweets"),
         M("What did Dina's doctor suggest?", ["trying swimming", "running", "playing the piano"], "trying swimming"),
         M("What does Boris dislike?", ["practising", "playing", "taking lessons"], "practising"),
         TF("Dina promises to call back in March.", "True"), G("Boris has started taking piano ___.", "lessons")]),
    "b1-modals-deduction": ("Who is at the door?",
        "Sofia: Grandad, someone is knocking. It must be Tom. Grandad: It can't be Tom. He's at work until six. It might be the postman. Sofia: The postman always comes in the morning, so it can't be him. "
        "It could be our neighbour. Grandad: She's on holiday, so it can't be her either. Sofia: Then it must be a delivery. Grandad: I ordered nothing. Sofia: Dad ordered new shelves, so it may well be them. "
        "Grandad: Open the door and see. Sofia: It's a man with a very big box! Grandad: You were right.",
        [M("Why can't it be Tom?", ["He is at work.", "He is on holiday.", "He is asleep."], "He is at work."),
         M("Why can't it be the postman?", ["He comes in the morning.", "He is ill.", "He is on holiday."], "He comes in the morning."),
         M("What is at the door?", ["a delivery of shelves", "the neighbour", "Tom"], "a delivery of shelves"),
         TF("Grandad ordered something.", "False"), G("The neighbour is on ___.", "holiday")]),
    "b1-reported-questions-commands": ("What did the doctor say?",
        "Nurse: Mrs Rose, I'll repeat what the doctor told you. She asked how long you had felt tired, and you said two weeks. She wanted to know if you slept well. Mrs Rose: I told her I didn't. "
        "Nurse: She told you to drink more water and to go to bed before eleven. She also asked whether you had changed your diet. Mrs Rose: I said I hadn't. Nurse: And she told you not to drink coffee after lunch. "
        "She asked me to book a blood test for Thursday. Mrs Rose: Did she say what time? Nurse: She said nine o'clock, and she warned you not to eat breakfast before the test.",
        [M("How long had Mrs Rose felt tired?", ["two weeks", "two months", "two days"], "two weeks"),
         M("What did the doctor tell her not to do after lunch?", ["drink coffee", "eat meat", "exercise"], "drink coffee"),
         M("When is the blood test?", ["Thursday at nine", "Thursday at eleven", "Friday at nine"], "Thursday at nine"),
         TF("Mrs Rose has changed her diet.", "False"), G("She was told to go to bed before ___.", ["eleven", "11"])]),
    "b1-may-might-could": ("Weekend plans",
        "Noah: Hi Mia. Mia: What are you doing at the weekend, Noah? Noah: I'm not sure. I might go camping if the weather's good. We could also visit my grandmother. Mia: She may not be at home. "
        "Noah: True, she might be at the lake house. I could phone her. Mia: If the trip is cancelled, we could see a film instead. Noah: That may be a better idea, because the forecast says it could rain heavily. "
        "Mia: There might be tickets left for Saturday. Noah: I'll check online. We may even manage both if we start early.",
        [M("What might Noah do if the weather is good?", ["go camping", "visit the lake house", "watch a film"], "go camping"),
         M("Where might Noah's grandmother be?", ["at the lake house", "at the cinema", "in the city"], "at the lake house"),
         M("What does the forecast say?", ["It could rain heavily.", "It will be sunny.", "It will snow."], "It could rain heavily."),
         TF("Mia thinks they should definitely go camping.", "False"), G("There might be ___ left for Saturday.", "tickets")]),
    "b1-narrative-tenses": ("A strange night",
        "Ben: Morning, Ann. Ann: Did you hear about the noise last night, Ben? Ben: No. What happened? Ann: I was sleeping when I heard a loud crash. I'd gone to bed early because I'd had a long day. "
        "I got up, put on my slippers and went downstairs. Ben: Weren't you scared? Ann: I was shaking. The lights were off, and the window was open. I realised that the wind had blown the vase off the table. "
        "While I was cleaning up, the cat jumped in, looking guilty. Ben: So the cat had opened the window? Ann: Probably! After that I couldn't sleep, so I made tea and read until morning.",
        [M("What woke Ann up?", ["a loud crash", "the cat", "the phone"], "a loud crash"),
         M("Why had she gone to bed early?", ["She'd had a long day.", "She was ill.", "She was bored."], "She'd had a long day."),
         M("What had probably opened the window?", ["the cat", "the wind", "a thief"], "the cat"),
         TF("Ann went back to sleep immediately.", "False"), G("Ann made ___ and read until morning.", "tea")]),
}
