"""B1 reading lessons (own texts, ~120-170 words). One per unit slug."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

READINGS = {
    "present-perfect": ("A year abroad",
        "Enkhjin has lived in Prague for a year. She has made a lot of friends and she has learned to cook Czech food. She hasn't visited every region yet, but she has seen the most famous castles. "
        "'I have changed a lot,' she says. 'I've become more independent. I have also improved my German, because many people here speak it.' Her mother has called her every Sunday since she left. "
        "Enkhjin has just booked a ticket home for the summer. She hasn't decided what to do after the holiday. 'I haven't made up my mind,' she says. 'Maybe I will stay another year.'",
        [M("How long has Enkhjin lived in Prague?", ["a year", "two years", "six months"], "a year"), M("What has she learned to cook?", ["Czech food", "sushi", "Mongolian dumplings"], "Czech food"),
         TF("She has visited every region.", "False"), M("What has she just done?", ["booked a ticket home", "found a job", "moved flat"], "booked a ticket home"), G("Her mother has called her every Sunday ___ she left.", "since")]),
    "b1-present-perfect-vs-past-simple": ("A career in photography",
        "Tuul became interested in photography when she was fifteen. She bought her first camera in 2015, and she took her first professional photos two years later. "
        "Since then she has worked for three magazines and has travelled to more than twenty countries. Last year she won a national prize for a picture of a snow leopard. "
        "'I have never been so proud,' she says. She has just opened her own studio, and she has already received several orders. 'When did you realise this was your career?' asks a reporter. "
        "'In 2018, when a newspaper published my photos on its front page.'",
        [M("When did Tuul buy her first camera?", ["in 2015", "in 2018", "last year"], "in 2015"), M("How many countries has she visited?", ["more than twenty", "ten", "three"], "more than twenty"),
         M("What did she win last year?", ["a national prize", "a camera", "a trip"], "a national prize"), TF("Her studio has already received orders.", "True"), G("She realised it was her career in ___.", "2018")]),
    "b1-present-perfect-continuous": ("Training for a marathon",
        "Bold has been training for the Ulaanbaatar marathon for six months. He has been running four times a week, and he has been eating more carefully. 'I'm tired because I've been getting up at five o'clock,' he says. "
        "His coach, who has been working with him since March, is pleased. 'He has been improving steadily.' Bold's knee has been hurting recently, so he has been resting more and swimming instead. "
        "His family has been supporting him all the way. 'My wife has been cooking healthy meals, and my children have been cheering me up,' he says. The race is in two weeks, and Bold feels ready.",
        [M("How long has Bold been training?", ["six months", "two weeks", "a year"], "six months"), M("Why is his knee a problem?", ["It has been hurting.", "He broke it.", "It is swollen from a fall."], "It has been hurting."),
         M("What has he been doing instead of running?", ["swimming", "cycling", "nothing"], "swimming"), TF("The race is next year.", "False"), G("Bold's wife has been cooking ___ meals.", "healthy")]),
    "b1-past-perfect": ("The surprise party",
        "When Sara got home on Friday evening, the house was dark and quiet. She thought everyone had forgotten her birthday. She had spent the whole day at work, and nobody had phoned her. "
        "She was feeling sad when she opened the door. Suddenly, the lights came on, and about twenty people shouted 'Happy birthday!' Her sister had invited all her friends and had prepared a big cake. "
        "Her husband had hidden the presents in the garage, and her neighbour had cooked all the food. 'I couldn't believe it,' Sara says. 'By the time I understood what was happening, I was crying with happiness.'",
        [M("Why was Sara sad?", ["She thought people had forgotten her birthday.", "She was ill.", "She lost her job."], "She thought people had forgotten her birthday."), M("Who had invited her friends?", ["her sister", "her husband", "her neighbour"], "her sister"),
         M("Where had the presents been hidden?", ["in the garage", "in the kitchen", "in the car"], "in the garage"), TF("The house was full of light when she arrived.", "False"), G("The neighbour had cooked all the ___.", "food")]),
    "b1-used-to": ("My grandfather's stories",
        "My grandfather used to live in the countryside. When he was a boy, he used to get up at five and look after the sheep. There weren't any cars, so he used to walk twelve kilometres to school. "
        "In winter he didn't use to wear a warm coat; his family was poor. He used to play games with stones because they didn't have toys. 'Life was harder,' he says, 'but we used to be happy.' "
        "Now he lives in the city and watches TV. He is used to the noise, but he still gets up at five every day. 'Old habits die hard,' he laughs.",
        [M("What did the grandfather use to do in the morning?", ["look after sheep", "go to school by bus", "watch TV"], "look after sheep"), M("How far did he walk to school?", ["twelve kilometres", "two kilometres", "twenty kilometres"], "twelve kilometres"),
         TF("He used to have a lot of toys.", "False"), M("When does he get up now?", ["at five", "at nine", "at noon"], "at five"), G("'Old ___ die hard,' he laughs.", "habits")]),
    "b1-state-activity-verbs": ("A phone shop",
        "Nara works in a phone shop. She knows a lot about every model, and she understands what customers want. Today a man is asking about a new phone. 'I don't like this one,' he says. 'It seems too big.' "
        "Nara is showing him a smaller model. 'This one belongs to our best range. It costs a bit more, but I think it's worth it.' The man is thinking about the price. "
        "'I need to see the camera.' Nara is taking a photo of the shop to show him. 'It looks great, doesn't it?' The man smiles. 'I'm having a difficult time choosing, but I love this one!'",
        [M("What does Nara know a lot about?", ["phone models", "cars", "computers"], "phone models"), M("What does the man think about the first phone?", ["It seems too big.", "It is cheap.", "It is broken."], "It seems too big."),
         TF("The smaller phone costs less.", "False"), M("What is Nara doing now?", ["taking a photo", "answering the phone", "writing a note"], "taking a photo"), G("The man says, 'I'm having a difficult time ___.'", "choosing")]),
    "b1-articles-pronouns-reflexive": ("Learning to be independent",
        "When I was sixteen, I decided to teach myself to cook. My parents were away, so I made myself a simple dinner. I burnt myself on the hot pan, and I cut myself with a knife! "
        "A neighbour, who lives next door, heard me shouting and came to help. 'Don't worry,' she said. 'We all hurt ourselves in the kitchen.' She showed me how to hold a knife safely. "
        "Now I cook for myself every day, and my friends often cook with me. It's a great way to enjoy yourself and save money. The best advice I got was this: don't be afraid to make mistakes by yourself.",
        [M("Why did the writer cook?", ["to teach himself/herself", "for a competition", "for a friend"], "to teach himself/herself"), M("Who came to help?", ["a neighbour", "a parent", "a friend"], "a neighbour"),
         TF("The writer's parents were at home.", "False"), M("What was the best advice?", ["Don't be afraid to make mistakes.", "Never cook alone.", "Always buy ready meals."], "Don't be afraid to make mistakes."), G("The writer burnt ___ on the hot pan.", "himself")]),
    "b1-so-such": ("An unforgettable trip",
        "It was such a beautiful day that we decided to take a boat trip on the lake. The water was so clear that we could see the fish. Our guide was such a funny man that we laughed all afternoon. "
        "There were so many birds that the sky looked black for a moment. We were so hungry that we ate all our sandwiches in ten minutes. "
        "Then the weather suddenly changed. It became so windy that the boat began to move too quickly. We got so wet that we had to change clothes. Even so, it was such a great adventure that nobody wanted to go home.",
        [M("Why did they decide to go on a boat?", ["The day was beautiful.", "They were bored.", "The guide asked them."], "The day was beautiful."), M("Why did they laugh?", ["The guide was funny.", "The boat sank.", "They saw a cat."], "The guide was funny."),
         TF("They ate their sandwiches very slowly.", "False"), M("What happened to the weather?", ["It became windy.", "It snowed.", "It stayed calm."], "It became windy."), G("It was such a great ___ that nobody wanted to go home.", "adventure")]),
    "b1-past-ability-permission-obligation": ("School life long ago",
        "When my mother was at school, students had to wear a uniform, and they weren't allowed to use mobile phones, because they didn't exist! They could play football at break, but they mustn't run in the corridors. "
        "She couldn't speak English at first, so she had to study hard. 'We weren't able to use computers,' she says, 'and we had to write everything by hand.' "
        "At sixteen she was allowed to choose her subjects. She could already sing well, and she was able to join the school choir. 'It was strict,' she says, 'but I learned a lot.'",
        [M("What did students have to wear?", ["a uniform", "sports clothes", "anything"], "a uniform"), M("What could they do at break?", ["play football", "use phones", "run in corridors"], "play football"),
         TF("Her mother was able to use computers at school.", "False"), M("What could she do at sixteen?", ["choose her subjects", "leave school", "drive"], "choose her subjects"), G("She was able to join the school ___.", "choir")]),
    "b1-future-continuous": ("Next summer",
        "This time next year, I'll be working in an office in London. I'll be living in a small flat near the river, and I'll be taking the underground to work every morning. "
        "My sister will be studying in Berlin, so we won't be seeing each other much. In July, however, we'll both be lying on a beach in Portugal! "
        "My parents won't be waiting at home alone, because they'll be visiting us. 'What will you be doing at nine o'clock tomorrow morning?' my friend asks. 'I'll be sitting in a lecture,' I say. 'And you?' 'I'll be sleeping!'",
        [M("Where will the writer be working next year?", ["in London", "in Berlin", "in Lisbon"], "in London"), M("Where will the sister be studying?", ["in Berlin", "in Portugal", "in London"], "in Berlin"),
         M("What will the writer be doing at nine tomorrow?", ["sitting in a lecture", "sleeping", "travelling"], "sitting in a lecture"), TF("The sister will be in Portugal in July.", "True"), G("The parents will be ___ them.", "visiting")]),
    "b1-future-forms-review": ("A new life in the countryside",
        "'We've decided: we're going to move to the countryside,' says Tuya. 'We're selling our flat next month, and the removal van is coming on the fifteenth.' "
        "Her husband will start his new job in September. The train leaves at seven, so he'll get up at six. 'I think it will be quiet there,' she says. 'Perhaps I will learn to grow vegetables. "
        "I'm sure we'll miss the city at first, but I know we'll be happier. The children are going to start a new school, so they'll make new friends. Look at those dark clouds! It's going to rain, so let's go inside.'",
        [M("When is the removal van coming?", ["on the fifteenth", "next year", "in September"], "on the fifteenth"), M("When will the husband start his job?", ["in September", "next month", "tomorrow"], "in September"),
         TF("Tuya is certain the children will be unhappy.", "False"), M("What is going to happen soon?", ["It's going to rain.", "The train will leave.", "The school will close."], "It's going to rain."), G("The family is going to move to the ___.", "countryside")]),
    "conditionals": ("If I could change the past",
        "'If I had studied harder, I would have gone to a better university,' says Gerel. 'If I won the lottery, I'd buy a house for my parents.' He also says, 'If I lived near the sea, I would swim every day.' "
        "Gerel is thirty and works in a bank. He often thinks about his life. 'If I hadn't missed that bus, I wouldn't have met my wife,' he says with a smile. 'She was on the same bus, and we started talking.' "
        "He tells his students: 'If you work hard, you will succeed. If you don't try, you won't know what you can do. And if you make a mistake, learn from it.'",
        [M("What would Gerel buy if he won the lottery?", ["a house for his parents", "a car", "a boat"], "a house for his parents"), M("How did Gerel meet his wife?", ["on a bus", "at university", "at work"], "on a bus"),
         TF("Gerel lives near the sea.", "False"), M("What is Gerel's advice?", ["Work hard and learn from mistakes.", "Never take risks.", "Buy lottery tickets."], "Work hard and learn from mistakes."), G("Gerel works in a ___.", "bank")]),
    "b1-passive-present-past": ("The history of chocolate",
        "Chocolate is made from the seeds of the cacao tree. The tree was first grown in South America about three thousand years ago. In the beginning, the seeds were used to make a bitter drink, which was served at special ceremonies. "
        "When the Spanish arrived, the drink was taken to Europe. Sugar was added, and chocolate became popular. In the nineteenth century, the first solid chocolate bar was produced. "
        "Today, millions of tonnes are eaten every year. Most cacao is grown in West Africa, and the beans are exported to factories around the world. It is said that chocolate makes people happy.",
        [M("Where was the cacao tree first grown?", ["in South America", "in Europe", "in Asia"], "in South America"), M("What was chocolate originally?", ["a bitter drink", "a bar", "a cake"], "a bitter drink"),
         TF("Sugar was never added to chocolate.", "False"), M("Where is most cacao grown today?", ["in West Africa", "in Spain", "in China"], "in West Africa"), G("The first solid chocolate bar was ___ in the nineteenth century.", "produced")]),
    "b1-reported-statements": ("The job interview",
        "Anu told her friend about her interview yesterday. 'The manager said that the company was growing fast,' she explained. 'She told me that they needed new people. "
        "She asked me about my experience, and I said that I had worked in a hotel for two years. She said that she was impressed. Then she told me that the job would start in April. "
        "I said that I could start immediately, and she replied that she would call me by Friday.' Her friend said, 'I think you'll get it.' Anu answered that she hoped so, but that she was very nervous.",
        [M("What did the manager say about the company?", ["It was growing fast.", "It was closing.", "It was small."], "It was growing fast."), M("How long had Anu worked in a hotel?", ["two years", "five years", "six months"], "two years"),
         TF("The manager said the job would start in April.", "True"), M("When would the manager call?", ["by Friday", "tomorrow", "next month"], "by Friday"), G("Anu said she was very ___.", "nervous")]),
    "b1-indirect-questions": ("At the tourist office",
        "'Excuse me, could you tell me where the museum is?' a tourist asks. The clerk smiles. 'Of course. Do you know how to get to the main square?' 'No, I don't,' says the tourist. "
        "'Can you tell me if there is a bus?' 'Yes. I'll show you where the bus stop is. I don't know what time the next bus leaves, but I can check.' 'Could you also tell me how much a ticket costs?' "
        "'It costs a thousand tugrik. Do you know whether you want a return ticket?' 'I'm not sure. I wonder if I'll need one.' The clerk gives him a map. 'This shows exactly where everything is.'",
        [M("What does the tourist want to find?", ["the museum", "a restaurant", "a hotel"], "the museum"), M("How much is a ticket?", ["a thousand tugrik", "five hundred", "five thousand"], "a thousand tugrik"),
         TF("The clerk knows the time of the next bus.", "False"), M("What does the clerk give the tourist?", ["a map", "a ticket", "a book"], "a map"), G("The tourist wonders if he'll need a ___ ticket.", "return")]),
    "b1-question-tags": ("A quiet evening",
        "'It's a lovely evening, isn't it?' says Bat. 'You don't mind the cold, do you?' His wife smiles. 'No, I don't. We can sit outside for a while, can't we?' "
        "They bring two cups of tea to the garden. 'You've turned off the lights, haven't you?' 'Yes, I have.' 'And the children are asleep, aren't they?' 'They went to bed an hour ago, didn't they?' "
        "Bat looks at the stars. 'You like this place, don't you?' 'I love it,' she says. 'We should stay here for ever, shouldn't we?' They laugh and finish their tea. 'Tomorrow will be sunny, won't it?' 'I hope so!'",
        [M("What are they drinking?", ["tea", "coffee", "juice"], "tea"), M("Where are they sitting?", ["in the garden", "in the kitchen", "in the car"], "in the garden"),
         TF("The children are awake.", "False"), M("What does Bat look at?", ["the stars", "the TV", "a book"], "the stars"), G("'Tomorrow will be sunny, ___ it?'", "won't")]),
    "b1-relative-clauses": ("My neighbourhood",
        "I live in a neighbourhood which is famous for its markets. The street where I live is full of small shops, and the woman who owns the bakery makes the best bread in the city. "
        "The man whose dog barks every morning lives next door. He's very friendly, which makes it easy to forgive the noise. There is a park, which has a playground, where children play after school. "
        "The café that opened last month is already popular. My best friend, who lives on the same street, says it's the place where everyone meets. I think this is the best place I've ever lived.",
        [M("What is the neighbourhood famous for?", ["its markets", "its museums", "its beaches"], "its markets"), M("Who makes the best bread?", ["the woman who owns the bakery", "the neighbour", "the writer"], "the woman who owns the bakery"),
         TF("The café opened a year ago.", "False"), M("Whose dog barks every morning?", ["the man next door's", "the baker's", "the writer's"], "the man next door's"), G("The park has a ___ where children play.", "playground")]),
    "b1-gerunds-infinitives": ("Learning to ride a horse",
        "I've always wanted to learn to ride a horse. Last month I decided to take lessons. My teacher, Mr Dorj, suggested starting with a quiet horse. 'Don't forget to hold the reins gently,' he said. "
        "At first I was afraid of falling, but I managed to stay on. I enjoy being outside, and I love feeling the wind. After two weeks I stopped worrying and began to relax. "
        "I'm looking forward to riding in the mountains next summer. My friends keep asking me to show them my skills, and I promise to take them with me. I'm interested in joining a riding club, too.",
        [M("What did the writer decide to do?", ["take riding lessons", "buy a horse", "move to the mountains"], "take riding lessons"), M("What was the writer afraid of?", ["falling", "the teacher", "the wind"], "falling"),
         TF("The writer hates being outside.", "False"), M("What does the writer promise to do?", ["take friends with him/her", "sell the horse", "stop riding"], "take friends with him/her"), G("The writer is looking forward to ___ in the mountains.", "riding")]),
    "b1-modals-deduction": ("The mystery of the empty house",
        "Every evening a light comes on in the empty house at the end of our street. Who could it be? It can't be the owner, because he moved abroad. It might be a thief, but a thief wouldn't turn on a light. "
        "It must be someone who has a key. Last night we saw a shadow, so somebody must be inside. My brother thinks it may be a ghost, but I don't believe in ghosts. "
        "It could be a student who is renting a room. Yesterday we noticed a bicycle outside. That's it! It must be the student. We should knock on the door and say hello.",
        [M("What happens every evening?", ["A light comes on in the empty house.", "A dog barks.", "A car stops."], "A light comes on in the empty house."), M("Why can't it be the owner?", ["He moved abroad.", "He is ill.", "He is a ghost."], "He moved abroad."),
         M("What did they see outside yesterday?", ["a bicycle", "a car", "a dog"], "a bicycle"), TF("The writer believes in ghosts.", "False"), G("It must be the ___.", "student")]),
}
