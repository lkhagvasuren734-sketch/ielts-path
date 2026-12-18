"""A1 listening lessons for units without one (and the older ones with unspoken names). Own content."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

LISTEN = {
    "be-and-basic-sentences": ("Meeting a new classmate",
        "Ryan: Hi! I'm Ryan. Are you new here? Darkhan: Yes, I am. My name is Darkhan. I'm from Ulaanbaatar. Ryan: Oh, I'm from Darkhan city! What a funny thing. Are you in my class? "
        "Darkhan: I think so. I'm in class 7B. Ryan: Me too! The teacher is Mr Hall. He's very kind. Darkhan: Great. Is the school big? Ryan: Yes, it is. The library is on the second floor. Let me show you.",
        [M("Where is Darkhan from?", ["Ulaanbaatar", "Darkhan city", "London"], "Ulaanbaatar"), M("Which class are they in?", ["7B", "7A", "8B"], "7B"),
         M("Where is the library?", ["on the second floor", "on the first floor", "next to the gym"], "on the second floor"), TF("The teacher is kind.", "True"), G("The teacher's name is Mr ___.", "Hall")]),
    "present-simple": ("A day in Isabel's life",
        "Reporter: Isabel, tell us about your day. Isabel: I get up at half past six. I have breakfast with my mother, and then I take the bus to work. Reporter: What do you do? "
        "Isabel: I work in a bank. I start at nine, and I finish at five. Reporter: Do you eat lunch at the office? Isabel: No, I don't. I usually eat in a small café near the bank. "
        "In the evening I cook dinner and watch a film. Reporter: Do you ever go out? Isabel: On Fridays I meet my friends.",
        [M("How does Isabel go to work?", ["by bus", "on foot", "by car"], "by bus"), M("Where does she usually eat lunch?", ["in a café", "at the office", "at home"], "in a café"),
         M("When does she meet her friends?", ["on Fridays", "on Sundays", "every evening"], "on Fridays"), TF("Isabel finishes work at five.", "True"), G("Isabel works in a ___.", "bank")]),
    "present-continuous": ("What's happening?",
        "Tom: Hi Ann, are you at home? Ann: No, I'm at the station. The train is arriving now. What are you doing, Tom? Tom: I'm cooking. My cousins are watching TV, and the dog is sleeping. "
        "Ann: It's very noisy here. People are shouting because the train is late. Tom: Are you waiting for Lisa? Ann: Yes, she's coming from Erdenet. Oh, I can see her! She's waving. Tom: Good. Bring her here.",
        [M("Where is Ann?", ["at the station", "at home", "at work"], "at the station"), M("What is Tom doing?", ["cooking", "watching TV", "sleeping"], "cooking"),
         M("Where is Lisa coming from?", ["Erdenet", "Darkhan", "the city"], "Erdenet"), TF("The train is on time.", "False"), G("Tom's dog is ___.", "sleeping")]),
    "a1-past-simple": ("What did you do?",
        "Anna: Hi Leo, did you have a good weekend? Leo: Yes, I did. On Saturday I met my friends, and we played basketball. Then we went to a restaurant. Anna: What did you eat? "
        "Leo: I had noodles, and my friend ordered a big salad. Anna: Did you pay by card? Leo: No, I paid cash. On Sunday I stayed at home. I didn't go out because it rained. Anna: What did you do? Leo: I read a book and called my parents.",
        [M("What did Leo do on Saturday?", ["played basketball", "went shopping", "stayed at home"], "played basketball"), M("What did Leo eat?", ["noodles", "salad", "pizza"], "noodles"),
         M("Why did he stay in on Sunday?", ["It rained.", "He was tired.", "He was ill."], "It rained."), TF("Leo paid by card.", "False"), G("On Sunday he read a ___.", "book")]),
    "a1-comparatives-superlatives": ("Which phone?",
        "Assistant: Good afternoon. Are you looking for a phone? Girl: Yes, I'm Megan, and I want something cheap. Assistant: This one is cheaper than that one, but the screen is smaller. "
        "Megan: Which phone is the best? Assistant: The silver one is the best, and it's also the most expensive. Megan: How much is it? Assistant: Nine hundred thousand tugrik. Megan: That's too much. "
        "I'll take the cheaper one. Is the battery good? Assistant: Yes, it's bigger than the old model.",
        [M("What does Megan want?", ["a cheap phone", "the best phone", "a big phone"], "a cheap phone"), M("Which phone is the most expensive?", ["the silver one", "the cheaper one", "the old model"], "the silver one"),
         M("What does Megan decide to buy?", ["the cheaper one", "the silver one", "the old model"], "the cheaper one"), TF("The silver phone costs nine hundred thousand.", "True"), G("The battery is ___ than the old model.", "bigger")]),
    "a1-going-to": ("Tomorrow's plans",
        "Dan: Are you free tomorrow, Mia? Mia: No, Dan, I'm going to help my grandmother. She's going to paint the kitchen, and I'm going to clean the windows. Dan: Sounds like hard work! "
        "Mia: It is, but we're going to have a big lunch afterwards. Dan: What's she going to cook? Mia: She's going to make dumplings. Dan: I'm going to visit the museum with my brother. "
        "It's going to be cold, so we're going to wear warm coats.",
        [M("What is Mia going to do tomorrow?", ["help her grandmother", "visit a museum", "paint her room"], "help her grandmother"), M("What is Mia's grandmother going to make?", ["dumplings", "soup", "cake"], "dumplings"),
         M("What are Dan and his brother going to do?", ["visit the museum", "go to the lake", "stay at home"], "visit the museum"), TF("It is going to be warm.", "False"), G("Mia is going to clean the ___.", "windows")]),
    "a1-articles-plurals": ("Packing a bag",
        "Mum: Are you ready for school, Boris? Boris: I'm packing my bag. I have two books, a pen and an apple. Mum: Take an umbrella too. There are some clouds. Boris: I don't have an umbrella. "
        "Mum: Look, there are three umbrellas in the box. Boris: These boxes are full of old shoes! Mum: The blue one is under the stairs. Boris: Found it! I also need a sandwich. Mum: There is a cheese sandwich on the table.",
        [M("What does Boris put in his bag?", ["two books, a pen and an apple", "three books", "a sandwich only"], "two books, a pen and an apple"), M("What does Mum say he should take?", ["an umbrella", "a coat", "shoes"], "an umbrella"),
         M("Where is the blue box?", ["under the stairs", "on the table", "in the kitchen"], "under the stairs"), TF("The sandwich is on the table.", "True"), G("The sandwich has ___ in it.", "cheese")]),
    "a1-this-that": ("At a flea market",
        "Seller: Hello! Look at this lamp. It's very old. Woman: How much is it? Seller: This one is twenty thousand, but that one over there is cheaper. Woman: Which one? Seller: That green one. "
        "It's twelve thousand. Woman: And these cups? Seller: Those cups on the shelf are mine, but these cups here are my cousin's. Woman: I like these. Seller: They're six thousand each. Woman: I'll take two cups and the green lamp.",
        [M("How much is the green lamp?", ["12,000", "20,000", "6,000"], "12,000"), M("How much is one cup?", ["6,000", "12,000", "2,000"], "6,000"),
         M("What does the woman buy?", ["two cups and the green lamp", "the old lamp", "one cup"], "two cups and the green lamp"), TF("The old lamp is cheaper than the green one.", "False"), G("The cups on the shelf belong to the ___.", "seller")]),
    "a1-imperatives": ("Cooking instructions",
        "Chef: Today we're making fried rice. First, wash your hands. Don't touch the knife. Cut the carrots into small pieces. Be careful! Now heat the oil, but don't make it too hot. "
        "Add the rice and stir it for five minutes. Don't stop stirring. Then put in the eggs and some salt. Please don't add too much salt. Finally, turn off the cooker and serve the rice on a hot plate.",
        [M("What do you do first?", ["wash your hands", "cut the carrots", "heat the oil"], "wash your hands"), M("How long do you stir the rice?", ["five minutes", "ten minutes", "one minute"], "five minutes"),
         M("What shouldn't you add too much of?", ["salt", "oil", "rice"], "salt"), TF("You should stop stirring.", "False"), G("Serve the rice on a hot ___.", "plate")]),
    "a1-possessives": ("Whose bag is it?",
        "Teacher: Is this your bag, Ann? Ann: No, it isn't mine. It's Sam's. Teacher: Sam, is this bag yours? Sam: Yes, it is. Thank you! And whose pencils are these? Teacher: They're Tom's, I think. "
        "Tom: No, mine are in my pocket. Those are the girls' pencils. Teacher: Then they're Ann's and Lisa's. Ann: Yes, mine are the red ones. Lisa: And my pen is the black one. Teacher: Good. Everything has an owner.",
        [M("Whose bag is it?", ["Sam's", "Ann's", "Tom's"], "Sam's"), M("What colour are Ann's pencils?", ["red", "black", "blue"], "red"),
         M("Where are Tom's pencils?", ["in his pocket", "on the desk", "in the bag"], "in his pocket"), TF("Lisa's pen is black.", "True"), G("Everything has an ___.", "owner")]),
    "a1-object-pronouns": ("A birthday present",
        "Girl: It's Mum's birthday on Sunday. What can we buy for her, Dad? Dad: I like flowers. She loves them. Girl: Yes, but I want to give her something special. Dad: Let's ask your brother. He knows her taste. "
        "Girl: I called him yesterday, but he didn't answer me. Dad: Then I'll send him a message. Girl: And we can make her a cake. I can make it with you. Dad: Good idea. Let's tell her it's a surprise. Girl: Don't tell her!",
        [M("When is Mum's birthday?", ["on Sunday", "on Saturday", "on Friday"], "on Sunday"), M("What does Mum love?", ["flowers", "cake", "books"], "flowers"),
         M("What will they make?", ["a cake", "a card", "dinner"], "a cake"), TF("The brother answered the phone.", "False"), G("Dad will send him a ___.", "message")]),
    "a1-there-is-are": ("Describing a classroom",
        "Teacher: Tell me about your new classroom, Amy. Amy: There are twenty desks and twenty chairs. There's a big window on the left. Teacher: Is there a computer? "
        "Amy: Yes, there's one on the teacher's desk, but there aren't any computers for students. Teacher: What about posters? Amy: There are three posters about animals, and there's a map of the world. "
        "Teacher: Is there a clock? Amy: No, there isn't. There's only a calendar.",
        [M("How many desks are there?", ["twenty", "ten", "thirty"], "twenty"), M("Where is the computer?", ["on the teacher's desk", "on a student's desk", "near the window"], "on the teacher's desk"),
         M("What is there on the wall instead of a clock?", ["a calendar", "a poster of the sun", "a flag"], "a calendar"), TF("There are computers for the students.", "False"), G("There are three posters about ___.", "animals")]),
    "a1-have-got": ("Family and pets",
        "Boy: Have you got any brothers or sisters, Mia? Mia: I've got one brother and two sisters. My brother has got a hamster, and my sisters have got a cat. Boy: Haven't you got a pet? "
        "Mia: No, I haven't, but I've got a goldfish at school. What about you? Boy: I've got a dog. He's got big ears and a long tail. Mia: How old is he? Boy: He's two. He hasn't got a name yet. Mia: Haven't you? Boy: I can't choose!",
        [M("How many sisters has Mia got?", ["two", "one", "three"], "two"), M("What has Mia's brother got?", ["a hamster", "a cat", "a dog"], "a hamster"),
         M("What has the boy got?", ["a dog", "a cat", "a goldfish"], "a dog"), TF("The boy's dog has got a name.", "False"), G("The dog is ___ years old.", ["two", "2"])]),
    "a1-question-words": ("The new student form",
        "Secretary: Hello. I need to ask you some questions. What's your name? Boy: Chris. Secretary: How do you spell that? Boy: B-A-T-B-A-Y-A-R. Secretary: Where do you live? Boy: In Bayanzurkh district. "
        "Secretary: When is your birthday? Boy: On the third of June. Secretary: Who is your teacher? Boy: Ms Reed. Secretary: Why do you want to join the club? Boy: Because I love music. Secretary: How old are you? Boy: Fourteen.",
        [M("Where does the boy live?", ["in Bayanzurkh district", "in the city centre", "in Darkhan"], "in Bayanzurkh district"), M("When is his birthday?", ["3 June", "13 June", "3 July"], "3 June"),
         M("Why does he want to join the club?", ["He loves music.", "His friends are there.", "He is bored."], "He loves music."), TF("The boy is fifteen.", "False"), G("His teacher is Ms ___.", "Reed")]),
    "a1-adverbs-frequency": ("A healthy life",
        "Presenter: Today I'm speaking with Dr Ana about healthy habits. Doctor, do you always eat breakfast? Doctor: Always. I never skip it. I usually have porridge and fruit. Presenter: Do you exercise? "
        "Doctor: I often walk to work, and I sometimes swim at the weekend. I rarely drive. Presenter: What about sweets? Doctor: I hardly ever eat them, but I occasionally have chocolate on Sundays. "
        "Presenter: And sleep? Doctor: I always go to bed before eleven.",
        [M("What does the doctor usually have for breakfast?", ["porridge and fruit", "eggs", "nothing"], "porridge and fruit"), M("How often does she swim?", ["sometimes", "always", "never"], "sometimes"),
         M("When does she have chocolate?", ["occasionally, on Sundays", "every day", "never"], "occasionally, on Sundays"), TF("The doctor often drives to work.", "False"), G("She goes to bed before ___.", ["eleven", "11"])]),
    "a1-prepositions": ("Finding the way",
        "Tourist: Excuse me, where's the museum? Woman: Go along this street and turn left at the bank. The museum is opposite the park, next to a small café. Tourist: Is it far? "
        "Woman: No, it's about five minutes on foot. It's between the café and the library. Tourist: Thank you. Is there a bus stop near it? Woman: Yes, behind the library. Tourist: And is the museum open on Sundays? "
        "Woman: Yes, from ten to five.",
        [M("Where do you turn left?", ["at the bank", "at the park", "at the café"], "at the bank"), M("Where is the museum?", ["opposite the park", "behind the bank", "next to the station"], "opposite the park"),
         M("Where is the bus stop?", ["behind the library", "in front of the café", "near the bank"], "behind the library"), TF("The museum is open on Sundays.", "True"), G("It is about five ___ on foot.", "minutes")]),
    "a1-can": ("A job advert",
        "Manager: Can you speak English, Ali? Ali: Yes, I can. I can also speak a little Chinese. Manager: Can you drive a van? Ali: Yes, but I can't drive a lorry. Manager: Can you use a computer? "
        "Ali: Yes, I can use Word and Excel. Manager: Can you work at weekends? Ali: I can work on Saturdays, but I can't work on Sundays. Manager: Can you start next Monday? Ali: Yes, I can.",
        [M("What can Ali speak besides English?", ["a little Chinese", "Russian", "Spanish"], "a little Chinese"), M("What can't Ali drive?", ["a lorry", "a van", "a car"], "a lorry"),
         M("When can't Ali work?", ["on Sundays", "on Saturdays", "on Mondays"], "on Sundays"), TF("Ali can start next Monday.", "True"), G("Ali can use Word and ___.", "Excel")]),
    "a1-like-want-would-like": ("In a restaurant",
        "Waiter: Good evening. What would you like to drink? Woman: I'd like a lemonade, please. My husband wants a coffee. Waiter: And to eat? Woman: I like fish, so I'll have the salmon. "
        "Man: I don't like fish. I'd like the chicken, please. Waiter: Would you like some rice or potatoes? Man: Potatoes, please. Woman: And we'd like to see the dessert menu later. Waiter: Of course. Would you like some water too? Woman: Yes, please.",
        [M("What does the woman order to drink?", ["a lemonade", "a coffee", "water"], "a lemonade"), M("What does the man want to eat?", ["chicken", "fish", "salad"], "chicken"),
         M("What do they want to see later?", ["the dessert menu", "the bill", "the wine list"], "the dessert menu"), TF("The man likes fish.", "False"), G("The man would like ___ with the chicken.", "potatoes")]),
    "a1-simple-vs-continuous": ("A busy Saturday",
        "Mia: What do you usually do on Saturdays, Ben? Ben: I usually go to the market, but today I'm helping my uncle. We're painting his house. Mia: Wow. Does he live far? Ben: No, he lives next door. "
        "He works at night, so he usually sleeps in the morning, but today he's working with me. Mia: What are you wearing? Ben: Old clothes! My mother never lets me wear good clothes for painting.",
        [M("What does Ben usually do on Saturdays?", ["go to the market", "paint houses", "sleep"], "go to the market"), M("What is Ben doing today?", ["helping his uncle", "going to the market", "working at night"], "helping his uncle"),
         M("Where does his uncle live?", ["next door", "far away", "in the city"], "next door"), TF("Ben is wearing good clothes.", "False"), G("His uncle works at ___.", "night")]),
    "a1-countable-some-any": ("Making a salad",
        "Mum: Let's make a salad, Peter. Is there any lettuce? Peter: Yes, there's some, but there aren't any tomatoes. Mum: Are there any cucumbers? Peter: There are two. Mum: OK. We need some onions too. "
        "Peter: How many do we need? Mum: Just one. Peter: Is there any cheese? Mum: There's a little, but there isn't much. I'll buy some more. Peter: And some oil? Mum: We have plenty.",
        [M("What is missing?", ["tomatoes", "lettuce", "cucumbers"], "tomatoes"), M("How many cucumbers are there?", ["two", "one", "three"], "two"),
         M("What will Mum buy?", ["some more cheese", "oil", "onions"], "some more cheese"), TF("There is a lot of cheese.", "False"), G("They have plenty of ___.", "oil")]),
    "a1-was-were": ("Last night's party",
        "Ann: Were you at Kate's party last night, Dan? Dan: Yes, I was, Ann. It was fantastic! There were about thirty people. Ann: Was the food good? Dan: It was delicious. The pizzas were hot, and the cake was huge. "
        "Ann: Were your sisters there? Dan: No, they weren't. They were at a concert. Ann: I wasn't there because I was ill. Dan: What a pity. Kate was sad, but she wasn't angry.",
        [M("How many people were at the party?", ["about thirty", "about ten", "about fifty"], "about thirty"), M("Where were Dan's sisters?", ["at a concert", "at the party", "at home"], "at a concert"),
         M("Why wasn't Ann at the party?", ["She was ill.", "She was busy.", "She was late."], "She was ill."), TF("The cake was small.", "False"), G("The pizzas were ___.", "hot")]),
}
