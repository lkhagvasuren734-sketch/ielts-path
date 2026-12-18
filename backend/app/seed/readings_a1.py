"""A1 reading lessons (own texts, 70-130 words). One per unit slug. Questions: M = multiple choice, TF = true/false, G = gap."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

READINGS = {
    "be-and-basic-sentences": ("My name is Tomoko",
        "Hello! My name is Tomoko. I am fourteen years old. I am from Japan, but I live in Ulaanbaatar now. My father is a teacher and my mother is a doctor. "
        "I have a little brother. His name is Ken. He is six. We are students at an international school. Our school is big and our teachers are very kind. I like my new city.",
        [M("How old is Tomoko?", ["twelve", "fourteen", "sixteen"], "fourteen"), M("Where does she live now?", ["in Tokyo", "in Seoul", "in Ulaanbaatar"], "in Ulaanbaatar"),
         M("What is her mother's job?", ["teacher", "doctor", "driver"], "doctor"), TF("Ken is her brother.", "True"), G("Tomoko and Ken are ___ at an international school.", "students")]),
    "a1-articles-plurals": ("A new flat",
        "Owen has a new flat in the city. It has a kitchen, a bathroom and two bedrooms. In the kitchen there is an old table and four chairs. There are two windows and a small balcony. "
        "Owen has an umbrella, a bag and some books. He puts the books on the shelf. The shelf is next to the window. He likes the flat because it is quiet. His friends have houses, but Owen likes the flat.",
        [M("How many bedrooms does the flat have?", ["one", "two", "three"], "two"), M("What is in the kitchen?", ["a table and chairs", "a sofa", "a bed"], "a table and chairs"),
         M("Where is the shelf?", ["next to the window", "in the bathroom", "on the balcony"], "next to the window"), TF("Owen's friends live in flats.", "False"), G("Owen likes the flat because it is ___.", "quiet")]),
    "a1-this-that": ("At the market",
        "Lucy is at the market with her friend. 'What's this?' she asks. 'This is a traditional hat,' says the seller. 'And what are those?' 'Those are leather boots.' "
        "Lucy likes these boots, but she thinks they are expensive. 'How much are these gloves?' she asks. 'Those gloves are ten thousand tugrik.' 'That's good. I'll take this pair, please.'",
        [M("What does the seller call 'this'?", ["a hat", "boots", "gloves"], "a hat"), M("What does Lucy think about the boots?", ["They are cheap.", "They are expensive.", "They are old."], "They are expensive."),
         M("How much are the gloves?", ["ten thousand tugrik", "two thousand tugrik", "twenty thousand tugrik"], "ten thousand tugrik"), TF("Lucy buys the boots.", "False"), G("Those boots are made of ___.", "leather")]),
    "a1-imperatives": ("Rules in the school library",
        "Welcome to our library! Please read these rules. Be quiet. Don't talk on the phone. Don't eat or drink in the library. Turn off your phone, please. Put the books back on the shelf after you read them. "
        "Don't write in the books. Ask the librarian if you need help. You can borrow three books for two weeks. Return them on time. Enjoy your reading!",
        [M("How many books can you borrow?", ["two", "three", "five"], "three"), M("Which is a rule?", ["Be quiet.", "Talk loudly.", "Eat in the library."], "Be quiet."),
         TF("You can write in the books.", "False"), M("Who can help you?", ["the librarian", "the teacher", "a friend"], "the librarian"), G("You can borrow books for two ___.", "weeks")]),
    "a1-possessives": ("Whose is it?",
        "There is a big party at our school. Everybody brings something. James's mother makes her special cake. Megan brings her guitar, and her brother brings his drums. "
        "The teachers bring their cameras. Who is the singer? It is Ella. Her voice is beautiful. The children's songs are very funny. At the end Mr Jake says, 'Thank you, students! The party is our best event of the year.'",
        [M("What does Megan bring?", ["her guitar", "a cake", "a camera"], "her guitar"), M("Who makes a cake?", ["James's mother", "Megan", "Mr Jake"], "James's mother"),
         M("Who is the singer?", ["Ella", "Megan", "James"], "Ella"), TF("The teachers bring drums.", "False"), G("The party is the school's ___ event of the year.", "best")]),
    "a1-object-pronouns": ("My friend Chimeg",
        "I have a good friend. Her name is Chimeg. I see her every day at school. We help each other with our homework. She likes music, so I give her new songs. "
        "She often calls me in the evening. Her parents are very kind. They invite me to dinner on Sundays, and I like them a lot. Chimeg says, 'My dog loves you, too!' It always runs to me when I arrive.",
        [M("Who is Chimeg?", ["the writer's friend", "the writer's sister", "a teacher"], "the writer's friend"), M("When do they have dinner?", ["on Sundays", "on Mondays", "every day"], "on Sundays"),
         M("What does the writer give Chimeg?", ["new songs", "books", "flowers"], "new songs"), TF("Chimeg's dog doesn't like the writer.", "False"), G("Chimeg often ___ the writer in the evening.", "calls")]),
    "a1-there-is-are": ("Our town",
        "There is a small town near my house. In the centre there is a big square. There are two banks and a post office in the square. There isn't a cinema, but there is a library and a park. "
        "In the park there are some trees and a lake. Are there any restaurants? Yes, there are three. There is also a market on Saturdays. There aren't many tourists, so it is quiet and clean.",
        [M("What is in the middle of the town?", ["a big square", "a lake", "a cinema"], "a big square"), M("How many restaurants are there?", ["two", "three", "five"], "three"),
         TF("There is a cinema in the town.", "False"), M("When is the market?", ["on Saturdays", "on Sundays", "every day"], "on Saturdays"), G("In the park there is a ___.", "lake")]),
    "a1-have-got": ("My family",
        "I have got a big family. I've got two brothers and one sister. My brothers haven't got short hair. They've got long, black hair! My sister has got blue eyes. "
        "My father has got a small car, but he hasn't got a garage. We have got a dog and two cats. The dog has got a very loud bark. Have you got any pets? I think pets are wonderful.",
        [M("How many brothers has the writer got?", ["one", "two", "three"], "two"), M("What colour are the sister's eyes?", ["blue", "brown", "green"], "blue"),
         M("What pets do they have?", ["a dog and two cats", "a bird", "two dogs"], "a dog and two cats"), TF("The father has got a garage.", "False"), G("The brothers have got long, black ___.", "hair")]),
    "present-simple": ("A day in the life of a nurse",
        "Oyun is a nurse. She works in a hospital in the city. She gets up at six o'clock and has a quick breakfast. She takes the bus to work. "
        "At the hospital she checks the patients and gives them their medicine. She doesn't have a long lunch, but she drinks tea with her colleagues. "
        "She finishes work at five. In the evening she cooks dinner and watches a film. Oyun loves her job because she helps people.",
        [M("What time does Oyun get up?", ["6:00", "7:00", "5:00"], "6:00"), M("How does she go to work?", ["by bus", "by car", "on foot"], "by bus"),
         M("What does she do at lunch?", ["drinks tea", "sleeps", "goes shopping"], "drinks tea"), TF("She finishes work at four.", "False"), G("Oyun loves her job because she ___ people.", "helps")]),
    "a1-question-words": ("An interview with a young footballer",
        "Reporter: Where do you come from? Player: I come from Darkhan. Reporter: When did you start playing football? Player: At age six. Reporter: Who is your favourite player? "
        "Player: Messi. Reporter: Why do you like him? Player: Because he is fast and clever. Reporter: What do you do on your free days? Player: I rest and play computer games. Reporter: How often do you train? Player: Six days a week.",
        [M("Where does the player come from?", ["Darkhan", "Erdenet", "Ulaanbaatar"], "Darkhan"), M("When did he start playing?", ["at age six", "at age ten", "last year"], "at age six"),
         M("Why does he like Messi?", ["He is fast and clever.", "He is tall.", "He is rich."], "He is fast and clever."), TF("He trains every day of the week.", "False"), G("He trains ___ days a week.", "six")]),
    "a1-adverbs-frequency": ("My weekly routine",
        "I always get up at seven. I usually walk to school with my friend. We often talk about music on the way. I sometimes have lunch in the school canteen, but I usually take sandwiches. "
        "I never eat fast food. After school I often study in the library. On Fridays I rarely stay at school because we finish early. At the weekend I always visit my grandmother. She never forgets my favourite cake!",
        [M("What time does the writer get up?", ["seven", "six", "eight"], "seven"), M("What does the writer never eat?", ["fast food", "sandwiches", "cake"], "fast food"),
         M("Who does the writer visit at the weekend?", ["a grandmother", "a teacher", "a friend"], "a grandmother"), TF("The writer usually has lunch in the canteen.", "False"), G("The writer ___ walks to school.", "usually")]),
    "a1-prepositions": ("Where is the museum?",
        "Tourist: Excuse me, where is the National Museum? Man: It's in the centre, next to the post office. Walk along this street and turn left at the bank. "
        "The museum is opposite the big park. It's between a café and a bookshop. It opens at ten in the morning and closes at six in the evening. It is closed on Mondays. Tourist: Thank you! Man: You're welcome. It takes about ten minutes on foot.",
        [M("Where is the museum?", ["next to the post office", "behind the bank", "in the park"], "next to the post office"), M("When does it close?", ["at 6 p.m.", "at 10 a.m.", "at 8 p.m."], "at 6 p.m."),
         M("Which day is it closed?", ["Monday", "Sunday", "Friday"], "Monday"), TF("The museum is between a café and a bookshop.", "True"), G("It takes about ten ___ on foot.", "minutes")]),
    "a1-can": ("Talent show",
        "Our school has a talent show. Alex can play the piano and he can sing very well. Sara can't sing, but she can dance. She can do difficult dances and she can run fast, too. "
        "Their friend Peter can't play any instrument, but he can do magic tricks. Can he really do magic? Yes, he can! The teachers can't believe it. After the show the children can eat pizza and drink juice.",
        [M("What can Alex do?", ["play the piano and sing", "dance and run", "do magic"], "play the piano and sing"), M("What can't Sara do?", ["sing", "dance", "run"], "sing"),
         M("What can Peter do?", ["magic tricks", "dance", "play the piano"], "magic tricks"), TF("The children can eat after the show.", "True"), G("Peter can't play any ___.", "instrument")]),
    "a1-like-want-would-like": ("At the café",
        "Waiter: What would you like? Ella: I'd like a coffee, please. And a piece of apple pie. I like sweet food. Waiter: Anything else? Ella: No, thank you. Her friend Jake looks at the menu. "
        "Jake: I want something warm, but I don't like coffee. Waiter: Would you like tea? Jake: Yes, I'd like a green tea. I love tea. Waiter: Would you like a sandwich too? Jake: No, thanks. I'm not hungry.",
        [M("What does Ella order?", ["coffee and apple pie", "tea and a sandwich", "juice"], "coffee and apple pie"), M("What does Jake order?", ["green tea", "coffee", "milk"], "green tea"),
         TF("Jake likes coffee.", "False"), M("Why doesn't Jake want a sandwich?", ["He isn't hungry.", "He has one.", "It is expensive."], "He isn't hungry."), G("Ella likes ___ food.", "sweet")]),
    "present-continuous": ("A busy Saturday",
        "It is Saturday afternoon and the park is full of people. Some children are playing football near the lake. A boy is riding his bike, and his sister is running after him. "
        "Two old men are sitting on a bench and they are talking. A woman is taking photos of the flowers. What am I doing? I'm sitting under a tree, I'm reading a book and I'm eating an apple. "
        "It isn't raining, so everybody is enjoying the sun.",
        [M("Where are the children playing football?", ["near the lake", "on the bench", "in the car"], "near the lake"), M("What is the woman doing?", ["taking photos", "riding a bike", "running"], "taking photos"),
         TF("It is raining.", "False"), M("What is the writer doing?", ["reading a book under a tree", "playing football", "riding a bike"], "reading a book under a tree"), G("Two old men are ___ on a bench.", "sitting")]),
    "a1-simple-vs-continuous": ("My brother's job",
        "My brother works in a bank. He usually wakes up early and goes to work by bus. He isn't working this week because he is on holiday. Right now he is lying on a beach in Thailand! "
        "He often calls me, and today he is telling me about the food. He likes spicy soup. In the evenings he usually reads, but this week he is learning to swim. I think he is having a great time.",
        [M("Where does the brother work?", ["in a bank", "in a school", "in a hospital"], "in a bank"), M("Where is he now?", ["on a beach in Thailand", "at work", "at home"], "on a beach in Thailand"),
         M("What is he learning this week?", ["to swim", "to cook", "to drive"], "to swim"), TF("He usually goes to work by car.", "False"), G("He likes ___ soup.", "spicy")]),
    "a1-countable-some-any": ("Making a salad",
        "Let's make a salad for dinner. Is there any lettuce? Yes, there is some in the fridge. We need some tomatoes, but there aren't many. How many do we need? About four. "
        "How much cheese is there? There isn't much, but it is enough. We don't need any bread. Is there any olive oil? Yes, there is a little oil in the bottle. Let's add a few olives and a lot of fresh herbs.",
        [M("What is in the fridge?", ["some lettuce", "some bread", "some oil"], "some lettuce"), M("How many tomatoes do they need?", ["about four", "about ten", "none"], "about four"),
         TF("They need some bread.", "False"), M("How much oil is there?", ["a little", "a lot", "none"], "a little"), G("There aren't ___ tomatoes.", "many")]),
    "a1-was-were": ("My last holiday",
        "Last summer I was in the countryside with my family. The weather was great. It was sunny and warm every day. We weren't in a hotel; we were in a small ger. "
        "My cousins were there, too. Where were they from? They were from Darkhan. The food was delicious and the views were beautiful. I wasn't tired in the evenings because I was happy. It was the best holiday!",
        [M("Where was the writer last summer?", ["in the countryside", "in a city", "abroad"], "in the countryside"), M("Where did they stay?", ["in a ger", "in a hotel", "in a flat"], "in a ger"),
         M("Where were the cousins from?", ["Darkhan", "Erdenet", "Seoul"], "Darkhan"), TF("The weather was bad.", "False"), G("The views were ___.", "beautiful")]),
}
