"""A2 reading lessons (own texts, ~100-150 words). One per unit slug."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

READINGS = {
    "past-simple": ("A weekend in the mountains",
        "Last weekend my friends and I went to the mountains. We left the city early on Saturday morning and arrived at noon. The sky was blue, so we decided to climb a hill. "
        "It took us three hours, and we were very tired at the top. We took a lot of photos, ate our sandwiches and watched the clouds. On the way down, Bold fell and hurt his knee, but he didn't cry. "
        "In the evening we made a fire and sang songs. On Sunday we packed our bags and came home. It was a short trip, but we all had a great time.",
        [M("When did they arrive?", ["at noon", "in the evening", "on Sunday"], "at noon"), M("How long did the climb take?", ["one hour", "three hours", "five hours"], "three hours"),
         M("What happened to Bold?", ["He hurt his knee.", "He lost his bag.", "He got lost."], "He hurt his knee."), TF("They stayed in the mountains for a week.", "False"), G("In the evening they made a ___ and sang songs.", "fire")]),
    "a2-past-simple-questions": ("An interview with a traveller",
        "Interviewer: When did you start travelling? Traveller: I started at nineteen, after school. Interviewer: Where did you go first? Traveller: I went to Vietnam. Interviewer: How long did you stay there? "
        "Traveller: About two months. Interviewer: Did you travel alone? Traveller: No, I didn't. I travelled with my brother. Interviewer: What did you like most? Traveller: The food! We ate noodles every day. "
        "Interviewer: Did you learn any Vietnamese? Traveller: Only a few words, but people were friendly. Interviewer: Why did you come home? Traveller: I ran out of money!",
        [M("Where did the traveller go first?", ["Vietnam", "Japan", "Thailand"], "Vietnam"), M("Who did the traveller go with?", ["his brother", "his friend", "nobody"], "his brother"),
         M("What did the traveller like most?", ["the food", "the weather", "the hotels"], "the food"), TF("The traveller learned a lot of Vietnamese.", "False"), G("The traveller came home because he ran out of ___.", "money")]),
    "a2-adverbs-manner": ("The new driver",
        "My sister Ana is learning to drive. At first she drove very slowly and carefully, and she held the wheel tightly. Her teacher spoke calmly and explained everything clearly. "
        "Ana listened carefully, but she sometimes forgot the rules. Last week she parked badly and hit a small post. She laughed nervously and said sorry. "
        "Now she drives much better. She turns the wheel gently and looks around quickly before she moves. 'You are driving well,' the teacher says. Ana smiles happily. Next month she is taking her test.",
        [M("How did Ana drive at first?", ["slowly and carefully", "fast", "badly"], "slowly and carefully"), M("How does the teacher speak?", ["calmly", "angrily", "quietly"], "calmly"),
         M("What happened last week?", ["She hit a post.", "She passed her test.", "She lost her licence."], "She hit a post."), TF("Ana now drives badly.", "False"), G("Next month Ana is taking her ___.", "test")]),
    "a2-past-continuous": ("What were you doing?",
        "On Friday evening there was a power cut in our street. At seven o'clock I was cooking dinner when the lights went out. My brother was watching a film, and my parents were sitting in the garden. "
        "It was dark, so I was looking for a candle when I heard a loud noise. It was a cat! It was running across the kitchen with a fish in its mouth. "
        "Everyone was laughing when the lights came back on an hour later. We ate dinner by candlelight, and it was lovely. Nobody was angry.",
        [M("What was the writer doing when the lights went out?", ["cooking dinner", "watching a film", "reading"], "cooking dinner"), M("What was the noise?", ["a cat", "a dog", "a car"], "a cat"),
         M("How long was the power cut?", ["an hour", "all night", "ten minutes"], "an hour"), TF("The parents were in the kitchen.", "False"), G("The family ate dinner by ___.", "candlelight")]),
    "a2-past-simple-vs-continuous": ("The lost phone",
        "Yesterday I was walking home from school when I realised that my phone wasn't in my bag. I stopped and looked everywhere. While I was searching, a girl came up to me. "
        "'Is this your phone?' she asked. 'I found it on the bus. It was ringing when I picked it up.' It was my mum. She was calling me because I was late! I thanked the girl and bought her an ice cream. "
        "When I got home, my mum was waiting at the door. I told her the story while we were having dinner. She laughed and said, 'Next time, check your bag at the bus stop.'",
        [M("Where did the girl find the phone?", ["on the bus", "at school", "in a shop"], "on the bus"), M("Who was calling?", ["the writer's mum", "a friend", "a teacher"], "the writer's mum"),
         M("What did the writer buy the girl?", ["an ice cream", "a book", "a drink"], "an ice cream"), TF("The writer was at home when the phone rang.", "False"), G("The writer told the story while they were having ___.", "dinner")]),
    "a2-going-to": ("Plans for the summer",
        "This summer is going to be exciting. First, I'm going to finish my exams in June. Then my family is going to visit my grandparents in the countryside. "
        "We aren't going to stay in a hotel; we're going to stay in my grandfather's house. I'm going to help him with the horses, and I'm going to learn to ride one. "
        "My sister is going to take a painting course in July. She says she is going to paint the mountains. In August we are all going to take a trip to the lake. "
        "It's going to be hot, so I'm going to swim every day. I can't wait!",
        [M("Where is the family going to stay?", ["in the grandfather's house", "in a hotel", "in a tent"], "in the grandfather's house"), M("What is the writer going to learn?", ["to ride a horse", "to paint", "to swim"], "to ride a horse"),
         M("What is the sister going to do in July?", ["take a painting course", "visit the lake", "work"], "take a painting course"), TF("The family is going to the lake in June.", "False"), G("It's going to be hot, so the writer is going to ___ every day.", "swim")]),
    "a2-will-future": ("A fortune teller",
        "'You will have a very interesting year,' says the fortune teller. 'In spring you will meet a new friend. You will travel to a warm country in summer, and you will learn something new. "
        "You won't have much money, but you will be happy.' She looks at my hand again. 'I think it will rain tomorrow, so take an umbrella.' I smile. 'Will I become famous?' I ask. "
        "'Maybe,' she says. 'Perhaps you will write a book. But I'm sure you won't forget this day.' I give her five thousand tugrik and I promise I'll come back next year to check her predictions.",
        [M("When will the writer meet a new friend?", ["in spring", "in summer", "in winter"], "in spring"), M("What will the weather be like tomorrow?", ["rainy", "sunny", "snowy"], "rainy"),
         M("Will the writer have a lot of money?", ["No, he/she won't.", "Yes, he/she will.", "We don't know."], "No, he/she won't."), TF("The fortune teller is sure the writer will be famous.", "False"), G("The writer will come back next ___.", "year")]),
    "a2-present-continuous-future": ("Arrangements for next week",
        "Next week is very busy for me. On Monday I'm meeting my English teacher at ten o'clock. On Tuesday evening I'm having dinner with my cousins. We're going to a new restaurant in the centre. "
        "On Wednesday my sister is arriving from Seoul. I'm collecting her from the airport at six. Thursday is free, so I'm staying at home. "
        "On Friday we're all driving to my uncle's farm, and we're staying there for the weekend. What are you doing next week? Are you working or relaxing? Write and tell me!",
        [M("When is the writer meeting the English teacher?", ["on Monday", "on Tuesday", "on Friday"], "on Monday"), M("Who is arriving on Wednesday?", ["the writer's sister", "the writer's cousin", "the writer's uncle"], "the writer's sister"),
         M("What is the writer doing on Thursday?", ["staying at home", "going to the airport", "visiting the farm"], "staying at home"), TF("They are going to the farm on Friday.", "True"), G("On Tuesday evening the writer is having dinner with his ___.", "cousins")]),
    "comparatives-superlatives": ("The three brothers",
        "Bat, Dorj and Tuvshin are brothers. Bat is the oldest. He is taller than Dorj, but Tuvshin is the tallest. Bat is more serious than his brothers, and Dorj is funnier. "
        "Tuvshin is the youngest, but he is the best student in the family. Dorj is a better football player than Bat, and he is faster than everybody. "
        "Their house is bigger than the neighbours' houses, and it has the most beautiful garden in the street. The brothers say their mother is the best cook in the world.",
        [M("Who is the oldest?", ["Bat", "Dorj", "Tuvshin"], "Bat"), M("Who is the tallest?", ["Tuvshin", "Dorj", "Bat"], "Tuvshin"),
         M("Who is the best student?", ["Tuvshin", "Bat", "Dorj"], "Tuvshin"), TF("Dorj is slower than Bat.", "False"), G("Their mother is the best ___ in the world.", "cook")]),
    "a2-as-as-too-enough": ("Choosing a flat",
        "Anu is looking for a flat. The first flat is not big enough for her family. It has only one bedroom, and it is too small. The second one is as big as the first one, but it isn't as expensive. "
        "It is quite cheap, but it is too far from the school. 'It isn't close enough,' says her husband. The third flat is perfect. It is as large as a house, and the rent is cheap enough. "
        "The kitchen is not as old as the other kitchens. The neighbours are very friendly. Anu says, 'It's not too noisy and not too dark. Let's take it!'",
        [M("Why doesn't Anu take the first flat?", ["It is too small.", "It is too expensive.", "It is too far."], "It is too small."), M("What is wrong with the second flat?", ["It is too far from the school.", "It is too old.", "It is too noisy."], "It is too far from the school."),
         TF("The third flat is too dark.", "False"), M("What does Anu decide?", ["to take the third flat", "to look again", "to take the first flat"], "to take the third flat"), G("The rent of the third flat is cheap ___.", "enough")]),
    "a2-quantifiers": ("A healthy week",
        "Zaya wants to eat a healthier diet. She doesn't eat much sugar now, and she drinks a lot of water. She has some fruit every morning, but she doesn't eat any chocolate. "
        "There isn't much meat in her fridge, but there are plenty of vegetables. Her friend asks, 'How many apples do you eat a day?' 'Only a few,' says Zaya. 'How much time do you exercise?' "
        "'I walk a little every day, and I do a lot of sport at the weekend.' She has too many snacks in her bag, but she is giving them away. 'I need a few more weeks,' she says, 'then I'll feel great!'",
        [M("What does Zaya drink a lot of?", ["water", "juice", "tea"], "water"), M("What is there plenty of in her fridge?", ["vegetables", "meat", "chocolate"], "vegetables"),
         M("How many apples does she eat a day?", ["a few", "a lot", "none"], "a few"), TF("Zaya eats a lot of chocolate.", "False"), G("She has too many ___ in her bag.", "snacks")]),
    "a2-must-have-to": ("Rules at a summer camp",
        "Welcome to Blue Lake Summer Camp! You must wear a hat in the sun. You mustn't swim alone. You have to be at breakfast by eight o'clock. "
        "You don't have to wear a uniform, but you must keep your room tidy. Children under twelve have to go to bed at nine. You don't have to bring your own towels because the camp has plenty. "
        "If you are ill, you must tell a teacher at once. You mustn't use your phone during lessons. These rules help everyone have a safe and happy holiday.",
        [M("What must you wear in the sun?", ["a hat", "a uniform", "boots"], "a hat"), M("When do you have to be at breakfast?", ["by eight o'clock", "at nine", "at seven"], "by eight o'clock"),
         TF("You have to wear a uniform.", "False"), M("What must you do if you are ill?", ["tell a teacher", "swim", "stay silent"], "tell a teacher"), G("You mustn't use your ___ during lessons.", "phone")]),
    "a2-should": ("Advice from a doctor",
        "Dr Saruul gives advice to her patients. 'You should sleep at least eight hours,' she tells a tired student. 'You shouldn't drink coffee in the evening.' "
        "To a man with a bad back, she says, 'You should do some gentle exercise, and you shouldn't sit for hours at your desk.' A child with a cold should stay at home and drink warm tea. "
        "'Should I take medicine?' asks the child's mother. 'Not yet,' says the doctor. 'He should rest first. If he has a fever tomorrow, you should call me.' Her advice is simple, and it works.",
        [M("What should the student do?", ["sleep at least eight hours", "drink more coffee", "study at night"], "sleep at least eight hours"), M("What shouldn't the man with the bad back do?", ["sit for hours", "walk", "swim"], "sit for hours"),
         M("What should the child drink?", ["warm tea", "cold juice", "milk"], "warm tea"), TF("The doctor says the child should take medicine now.", "False"), G("If he has a fever tomorrow, you should ___ me.", "call")]),
    "a2-indefinite-possessive-pronouns": ("The school bag mix-up",
        "After the school trip, there are some bags on the bus, and nobody knows whose they are. 'Is this yours?' the teacher asks Nara. 'No, mine is blue.' Someone left a red jacket on the seat. "
        "'Is it his?' 'No, it's hers.' The teacher opens a bag and finds a lunch box and a book. 'Does anybody know whose these are?' Everybody looks at each other. Nobody speaks. "
        "At last Tuya says, 'They're ours! My brother and I left them this morning.' The teacher laughs. 'Everything has an owner,' she says. 'Next time, take everything you brought home.'",
        [M("What colour is Nara's bag?", ["blue", "red", "black"], "blue"), M("Whose is the red jacket?", ["a girl's", "the teacher's", "Nara's"], "a girl's"),
         M("Who owns the lunch box and the book?", ["Tuya and her brother", "the teacher", "Nara"], "Tuya and her brother"), TF("Everybody knows whose the bags are at the start.", "False"), G("'Everything has an ___,' says the teacher.", "owner")]),
    "a2-defining-relative-clauses": ("My favourite places",
        "The café where I study is on Peace Avenue. It's a place that is quiet in the morning. The woman who works there knows my name and the coffee that I like. "
        "The park which is next to the café has a lake where children feed ducks. Near the park there is a bookshop that sells English books. The man who owns the bookshop gives me a discount "
        "because I'm a student. These are the places that make my day better. My friend, who lives in another city, says he wants a café like mine.",
        [M("Where is the café?", ["on Peace Avenue", "next to the lake", "near the school"], "on Peace Avenue"), M("Who gives the writer a discount?", ["the man who owns the bookshop", "the woman at the café", "a teacher"], "the man who owns the bookshop"),
         M("What do children do at the lake?", ["feed ducks", "swim", "fish"], "feed ducks"), TF("The writer's friend lives in the same city.", "False"), G("The bookshop sells ___ books.", "English")]),
    "a2-first-conditional": ("Weekend plans",
        "'If the weather is nice on Saturday, we'll go to the lake,' says Dad. 'If it rains, we'll stay at home and play board games.' Mum adds, 'If you finish your homework, you can invite a friend.' "
        "My brother says, 'If Ariuna comes, I'll cook pancakes.' I say, 'If we go to the lake, I'll take my camera.' It's Friday evening now. I look at the sky. If it rains, I won't be happy. "
        "I check my phone: the forecast says sunny. I smile. If everything goes well, tomorrow will be a perfect day.",
        [M("What will they do if the weather is nice?", ["go to the lake", "play board games", "go shopping"], "go to the lake"), M("What will the brother do if Ariuna comes?", ["cook pancakes", "play football", "go home"], "cook pancakes"),
         M("What does the forecast say?", ["sunny", "rainy", "cloudy"], "sunny"), TF("The writer is sure it will rain.", "False"), G("If they go to the lake, the writer will take a ___.", "camera")]),
    "a2-present-perfect-experience": ("Have you ever…?",
        "I have visited five countries, but I have never been to Africa. I've tried sushi, and I've eaten snails in France. I haven't ridden a camel, but my sister has. "
        "She has also climbed a mountain and swum with dolphins. Have you ever met a famous person? I haven't, but my father has met a football player. "
        "I've never broken a bone, and I've never lost my passport. I have read a lot of books this year, and I've seen all the Harry Potter films twice. What about you? What have you done that is special?",
        [M("Which continent has the writer never visited?", ["Africa", "Asia", "Europe"], "Africa"), M("What has the sister done?", ["ridden a camel", "eaten snails", "lost a passport"], "ridden a camel"),
         M("Who has met a football player?", ["the writer's father", "the writer", "the sister"], "the writer's father"), TF("The writer has broken a bone.", "False"), G("The writer has seen the Harry Potter films ___.", "twice")]),
    "a2-present-perfect-for-since": ("How long?",
        "Naran has lived in this town for ten years. He has worked at the same bakery since 2018. He has known his best friend, Gan, since they were children. "
        "They have played chess together every Saturday for six years. Naran hasn't been on holiday since last summer. He has wanted a new bike for months, but he hasn't saved enough money yet. "
        "'How long have you had your bakery job?' a customer asks. 'Since I left school,' says Naran. 'I've made bread for a long time, and I still love it.'",
        [M("How long has Naran lived in the town?", ["for ten years", "since 2018", "for six years"], "for ten years"), M("How often do Naran and Gan play chess?", ["every Saturday", "every day", "every month"], "every Saturday"),
         M("When was Naran's last holiday?", ["last summer", "last year", "this month"], "last summer"), TF("Naran has already bought a new bike.", "False"), G("Naran has worked at the bakery ___ 2018.", "since")]),
}
