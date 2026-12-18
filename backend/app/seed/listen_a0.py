"""A0 listening lessons (very short, slow-speech friendly; own content). slug -> (title, script, questions)."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

LISTEN = {
    "a0-hello-be": ("Meeting a new student",
        "Teacher: Hello! I'm Mrs Green. What's your name? Boy: Hello, Mrs Green. My name is Jake. Teacher: Nice to meet you, Jake. Where are you from? Boy: I'm from Mongolia. I'm twelve years old. "
        "Teacher: Welcome to our class. This is Anna. She is from England. Anna: Hi, Jake! Boy: Hi, Anna. Nice to meet you.",
        [M("What is the teacher's name?", ["Mrs Green", "Anna", "Jake"], "Mrs Green"), M("Where is the new student from?", ["Mongolia", "England", "Russia"], "Mongolia"),
         M("How old is Jake?", ["twelve", "ten", "fifteen"], "twelve"), TF("Anna is from England.", "True"), G("Jake is ___ years old.", ["twelve", "12"])]),
    "a0-be-questions": ("At the airport",
        "Officer: Good morning. What's your name, please? Woman: I'm Maria Lopez. Officer: Where are you from, Maria? Woman: I'm from Spain. Officer: Are you a student? "
        "Woman: No, I'm not. I'm a doctor. Officer: Is this your first visit? Woman: Yes, it is. Officer: Enjoy your stay in Manchester.",
        [M("What is the woman's job?", ["a doctor", "a student", "a teacher"], "a doctor"), M("Where is she from?", ["Spain", "Italy", "Mexico"], "Spain"),
         M("Is it her first visit?", ["Yes, it is.", "No, it isn't.", "She doesn't say."], "Yes, it is."), TF("Maria is a student.", "False"), G("The officer says: Enjoy your ___.", "stay")]),
    "a0-this-that-prices": ("In a shop",
        "Seller: Hello. Can I help you? Girl: Yes, please. How much is this hat? Seller: That hat is ten thousand tugrik. Girl: And these gloves? Seller: Those gloves are five thousand. "
        "Girl: Hmm. This scarf is nice. How much is it? Seller: It's eight thousand. Girl: I'll take the hat and the scarf, please. Seller: That's eighteen thousand, please.",
        [M("How much is the hat?", ["10,000", "5,000", "8,000"], "10,000"), M("What does the girl buy?", ["a hat and a scarf", "gloves and a hat", "a scarf and gloves"], "a hat and a scarf"),
         M("How much does she pay?", ["18,000", "13,000", "23,000"], "18,000"), TF("The gloves cost five thousand.", "True"), G("The scarf is ___ thousand tugrik.", ["eight", "8"])]),
    "a0-possessives": ("A family photo",
        "Boy: This is my family, Mrs Brown. Teacher: Who is this man, Dan? Boy: That's my father. His name is Peter. And this is my mother. Her name is Kate. Teacher: Is this your sister? "
        "Boy: No, that's my cousin. Her name is Lily. My sister is here. Her name is Zoe. She is six. Teacher: And this dog? Boy: It's our dog. His name is Max.",
        [M("What is Dan's father's name?", ["Peter", "Max", "Kate"], "Peter"), M("Who is Lily?", ["his cousin", "his sister", "his mother"], "his cousin"),
         M("How old is Zoe?", ["six", "ten", "sixteen"], "six"), TF("Max is a cat.", "False"), G("Dan's mother's name is ___.", "Kate")]),
    "a0-present-simple-i-you-we": ("What do you like?",
        "Ella: Hi Tom! Do you like pizza? Tom: Yes, I do. I eat it every Friday. Ella: Me too. We have pizza at home on Fridays. Do you drink milk? Tom: No, I don't. I drink tea. "
        "Ella: I don't like tea. I drink juice. Tom: Do you play football, Ella? Ella: No, I don't. I play tennis with my friends on Sundays.",
        [M("When does Tom eat pizza?", ["on Fridays", "on Sundays", "every day"], "on Fridays"), M("What does Tom drink?", ["tea", "milk", "juice"], "tea"),
         M("What does Ella play?", ["tennis", "football", "basketball"], "tennis"), TF("Ella likes tea.", "False"), G("Ella plays tennis on ___.", ["Sundays", "sundays"])]),
    "a0-present-simple-he-she": ("A busy day",
        "Mum: What time does Dad get up? Boy: He gets up at six. He drinks coffee and reads the news. Mum: And your sister? Boy: She gets up at seven. She eats breakfast, then she goes to school by bus. "
        "Mum: What does Grandma do? Boy: She works in the garden every morning. She doesn't watch TV in the day. Mum: Good. And you? Boy: I get up late! I leave at eight.",
        [M("What time does Dad get up?", ["6:00", "7:00", "8:00"], "6:00"), M("How does his sister go to school?", ["by bus", "on foot", "by car"], "by bus"),
         M("What does Grandma do every morning?", ["works in the garden", "watches TV", "goes shopping"], "works in the garden"), TF("The boy leaves at eight.", "True"), G("Dad drinks ___ and reads the news.", "coffee")]),
    "a0-can-like-ing": ("A new hobby",
        "Megan: Hi Owen! Can you swim? Owen: Yes, I can. I swim every Saturday. Can you, Megan? Megan: No, I can't, but I can ride a bike. I like riding in the park. Owen: I don't like cycling. I love playing the guitar. "
        "Megan: Can you sing too? Owen: No, I can't. I hate singing! Megan: Let's go swimming on Saturday. I want to learn. Owen: Great. I can teach you.",
        [M("What can Megan do?", ["ride a bike", "swim", "play the guitar"], "ride a bike"), M("What does Owen love doing?", ["playing the guitar", "singing", "cycling"], "playing the guitar"),
         M("What do they decide to do on Saturday?", ["go swimming", "go cycling", "play music"], "go swimming"), TF("Owen can sing.", "False"), G("Megan wants to learn to ___.", "swim")]),
    "a0-present-continuous": ("A phone call",
        "Mia: Hello, Sam? What are you doing? Sam: Hi, Mia! I'm watching a film. My brother is cooking dinner, and my parents are visiting friends. Mia: Is it raining there? Sam: Yes, it is, and my sister is playing in the kitchen. "
        "Mia: I'm sitting in the park. The sun is shining. Sam: Lucky you! Are you reading? Mia: No, I'm not. I'm listening to music. Sam: I'm coming to the park in ten minutes.",
        [M("What is Sam doing?", ["watching a film", "cooking dinner", "reading"], "watching a film"), M("What is the weather like where Mia is?", ["sunny", "rainy", "snowy"], "sunny"),
         M("What is Mia doing?", ["listening to music", "reading", "swimming"], "listening to music"), TF("Sam's parents are at home.", "False"), G("Sam is coming to the park in ___ minutes.", ["ten", "10"])]),
    "a0-was-were": ("Where were you?",
        "Mum: Where were you yesterday, Ruby? Girl: I was at my friend's house. Mum: Was Ella there too? Girl: Yes, she was. We were in the garden because it was sunny. Mum: Was your brother with you? "
        "Girl: No, he wasn't. He was at school. Mum: Were you hungry? Girl: Yes, we were! We were very hungry, so we ate a lot of cake.",
        [M("Where was Ruby yesterday?", ["at a friend's house", "at school", "at the park"], "at a friend's house"), M("Why were they in the garden?", ["It was sunny.", "It was cold.", "It was late."], "It was sunny."),
         M("Where was her brother?", ["at school", "in the garden", "at home"], "at school"), TF("They were hungry.", "True"), G("They ate a lot of ___.", "cake")]),
    "a0-past-simple-regular": ("What did you do?",
        "Teacher: What did you do at the weekend, Ben? Ben: I visited my grandmother on Saturday. We cooked soup together, and I watched TV. Teacher: Did you walk to her house? "
        "Ben: No, I didn't. I walked to the bus stop, and I waited for ten minutes. Teacher: And on Sunday? Ben: I stayed at home and I cleaned my room. I played a game, too.",
        [M("Who did Ben visit?", ["his grandmother", "his teacher", "his friend"], "his grandmother"), M("What did they cook?", ["soup", "cake", "rice"], "soup"),
         M("What did he do on Sunday?", ["cleaned his room", "visited a friend", "went to school"], "cleaned his room"), TF("Ben walked all the way to her house.", "False"), G("He waited ten ___ at the bus stop.", "minutes")]),
    "a0-past-simple-irregular": ("My weekend",
        "Noah: Hi Megan! How was your weekend? Megan: It was good, Noah. I went to the city with my cousin. We saw a film and had lunch in a café. Noah: What did you eat? Megan: I ate pasta, and she had a sandwich. "
        "Then we bought some shoes. Noah: Did you take the bus home? Megan: No, we took a taxi because it was late. Noah: I did nothing. I just slept!",
        [M("Where did Megan go?", ["to the city", "to the mountains", "to school"], "to the city"), M("What did Megan eat?", ["pasta", "a sandwich", "rice"], "pasta"),
         M("How did they get home?", ["by taxi", "by bus", "on foot"], "by taxi"), TF("Noah went to the city too.", "False"), G("They bought some ___.", "shoes")]),
    "a0-going-to": ("Weekend plans",
        "Mia: What are you going to do this weekend, Noah? Noah: I'm going to visit my uncle, Mia. Then I'm going to play football. Mia: Is it going to rain? Noah: No, it isn't. It's going to be sunny. "
        "What about you? Mia: I'm going to go to Windermere with my family. We're going to swim and take photos. Noah: Lucky you! Mia: We're going to leave on Friday night.",
        [M("What is Noah going to visit?", ["his uncle", "a museum", "a lake"], "his uncle"), M("What will the weather be like?", ["sunny", "rainy", "windy"], "sunny"),
         M("When is Mia's family going to leave?", ["Friday night", "Saturday morning", "Sunday"], "Friday night"), TF("Mia is going to stay at home.", "False"), G("Mia's family is going to swim and take ___.", "photos")]),
}
