"""IELTS practice sets 3 and 4 (original texts)."""
from app.seed.ielts_sets_lib import make_test, part, speaking_parts, writing_part

# ---------------- SET 3 ----------------
S3_LA = """Mechanic: Good morning, Pedal Point Cycle Workshop.
Customer: Hi, I'd like to book a repair for my bike.
Mechanic: Of course. What's your name, please?
Customer: Hana Kobayashi. K, O, B, A, Y, A, S, H, I.
Mechanic: Thank you. What kind of bike is it?
Customer: It's a mountain bike, a green one.
Mechanic: And what's the problem?
Customer: The back brake isn't working properly, and one of the tyres keeps losing air.
Mechanic: We can fix both. A brake repair is fifteen pounds, and a new inner tube is eight pounds, plus labour.
Customer: How long will it take?
Mechanic: We normally need the bike for two days. You could bring it in on Friday and collect it on Monday.
Customer: That's fine. Do you open on Saturdays?
Mechanic: Yes, from nine until one. During the week we close at half past five.
Customer: Perfect. Where exactly are you?
Mechanic: We're at number 27 Canal Street, next to the pharmacy.
Customer: Great, I'll bring it in on Friday afternoon."""
S3_LB = """Guide: Welcome to the City Museum. Before you explore, I'd like to give you a short introduction to how the building is organised.
The museum is on four floors. On the ground floor you will find the entrance hall, the shop and a cloakroom, where you can leave coats and bags free of charge. The first floor is devoted to local history, from the founding of the town to the industrial age. Please note that this floor is closed on Mondays for cleaning.
The most popular exhibition is on the second floor. It is called "Lives in Letters" and shows more than two hundred letters, postcards and diaries written by ordinary people over the last three centuries. Visitors often tell us that this is the exhibition they remember most.
On the top floor there is a workshop for families, where children can try printing with old wooden blocks. It runs every Sunday at eleven, and no booking is needed.
Finally, a word about photography. You may take photographs without flash in all galleries except the second floor, where light can damage the paper. If you would like a guided tour of the whole museum, these run twice a day and cost four pounds per person."""
SET3 = {
    "listening": [
        part("Section 1: Bicycle repair", "1-р хэсэг: Дугуйн засвар", [
            ("g", "Surname: ___", ["Kobayashi"], "Spelled K-O-B-A-Y-A-S-H-I."), ("g", "Type of bike: ___ bike", ["mountain"], "A mountain bike."),
            ("g", "Colour: ___", ["green"], "A green one."), ("g", "Problem 1: the back ___ is not working", ["brake"], "The back brake."),
            ("g", "Problem 2: a ___ loses air", ["tyre", "tire"], "One of the tyres keeps losing air."), ("g", "Brake repair costs £___", ["15", "fifteen"], "Fifteen pounds."),
            ("g", "New inner tube costs £___", ["8", "eight"], "Eight pounds."), ("g", "Collect the bike on ___", ["Monday"], "Bring it Friday, collect Monday."),
            ("g", "Saturday opening: 9 a.m. to ___ p.m.", ["1", "one"], "From nine until one."), ("g", "Address: 27 ___ Street", ["Canal"], "27 Canal Street."),
        ], script=S3_LA, minutes=8),
        part("Section 2: City Museum introduction", "2-р хэсэг: Хотын музейн танилцуулга", [
            ("m", "On the ground floor visitors can", ["leave bags free of charge", "see local history", "join a workshop"], "A", "The cloakroom is free."),
            ("m", "The first floor is closed on", ["Sundays", "Mondays", "Fridays"], "B", "Closed on Mondays for cleaning."),
            ("m", "The exhibition 'Lives in Letters' shows", ["old maps", "wooden blocks", "letters, postcards and diaries"], "C", "Letters, postcards and diaries."),
            ("m", "The family workshop runs on", ["Saturdays", "Sundays", "Mondays"], "B", "Every Sunday at eleven."),
            ("m", "Photographs without flash are not allowed on the", ["first floor", "second floor", "top floor"], "B", "Light can damage the paper."),
            ("g", "The ground floor has an entrance hall, a shop and a ___", ["cloakroom"], "A cloakroom."),
            ("g", "Local history runs from the founding of the town to the ___ age", ["industrial"], "To the industrial age."),
            ("g", "'Lives in Letters' has more than ___ items", ["200", "two hundred"], "More than two hundred."),
            ("g", "Children can try ___ with old wooden blocks", ["printing"], "Printing."),
            ("g", "A guided tour costs £___ per person", ["4", "four"], "Four pounds."),
        ], script=S3_LB, minutes=8),
    ],
    "reading": [
        part("Reading Passage 1: Recovering coral reefs", "Унших эх 1: Шүрэн хад сэргэж байна", [
            ("t", "Coral reefs cover a large part of the ocean floor.", "false", "They cover only a small fraction."),
            ("t", "Warmer water can cause corals to lose their colour.", "true", "Bleaching."),
            ("t", "Bleached corals always die.", "false", "Some recover if the water cools."),
            ("t", "Replanting projects have been tried in several places.", "true", "Paragraph D."),
            ("t", "Tourists are the main cause of reef damage.", "not given", "No ranking of causes."),
            ("m", "What do the algae inside corals provide?", ["shelter", "food", "protection from waves"], "B", "They provide food."),
            ("m", "Corals grown in nurseries are", ["attached to damaged reefs", "sold to divers", "kept in tanks forever"], "A", "Attached to damaged reefs."),
            ("m", "The writer's attitude towards replanting is", ["completely negative", "cautiously positive", "uninterested"], "B", "Helpful, but cannot replace protection."),
            ("g", "Healthy reefs provide a home for a quarter of all marine ___.", ["species"], "Marine species."),
            ("g", "Corals in nurseries grow on small ___.", ["frames"], "Fragments grow on frames."),
        ], passage="""Recovering coral reefs

A. Coral reefs cover only a small fraction of the ocean floor, yet they provide a home for roughly a quarter of all marine species. They also protect coasts from storms and supply food and income to millions of people who live nearby.

B. Corals are tiny animals that live in partnership with algae. The algae live inside the coral's tissue and give it food and its bright colour. When the sea becomes too warm, the coral expels the algae and turns white, a process known as bleaching. A bleached coral is not dead, but it is starving, and if the water stays warm for too long it will die.

C. Fortunately, some reefs have shown remarkable powers of recovery. When the water cools and nothing else disturbs them, bleached corals can regain their algae within weeks. Scientists have noticed that reefs which are far from polluted rivers and are not over-fished recover fastest.

D. In several places, divers have tried to speed up the process. Small fragments of healthy coral are collected and grown on frames in underwater nurseries. After a year or two they are attached to damaged reefs, where they grow into new colonies. Early results are encouraging, although the method is slow and expensive.

E. Most experts agree that replanting is helpful but cannot replace protection. Unless the causes of warming are addressed, they argue, any new coral will face the same danger as the old.""", limit="one", what="sentences", minutes=20),
        part("Reading Passage 2: The story of the postal service", "Унших эх 2: Шуудангийн түүх", [
            ("y", "The writer believes the penny post changed ordinary people's lives.", "yes", "It made letters cheap enough for ordinary people."),
            ("y", "The writer thinks letters are more personal than emails.", "not given", "No comparison is made."),
            ("y", "The writer says the railways were essential to faster delivery.", "yes", "Railways carried mail faster."),
            ("y", "The writer feels that postal services have no future.", "no", "They are adapting to parcels."),
            ("m", "Before the reform, who usually paid for a letter?", ["the sender", "the receiver", "the government"], "B", "The receiver paid."),
            ("m", "After the reform, the number of letters", ["fell slightly", "stayed the same", "increased sharply"], "C", "Rose sharply."),
            ("m", "Today the main growth in postal services comes from", ["parcels", "postcards", "telegrams"], "A", "Online shopping parcels."),
            ("g", "Before the reform, the cost of a letter depended on how ___ it travelled.", ["far"], "Depended on how far it travelled."),
            ("g", "The first adhesive ___ was sold in 1840.", ["stamp"], "Adhesive stamp."),
            ("g", "Letters were carried on the ___, which made delivery faster.", ["railways", "railway"], "Railways."),
        ], passage="""The story of the postal service

A. For most of history, sending a letter was a privilege of the rich. Before the nineteenth century the cost of posting a letter depended on how far it travelled, and it was usually the person who received the letter, not the sender, who had to pay. Many people refused to accept letters because they could not afford them.

B. In 1840 a reform changed everything. A single low price was introduced for letters sent anywhere in the country, and the sender paid in advance by buying a small adhesive stamp. Since the idea was simple and cheap, it was soon copied in many other countries.

C. The effect was dramatic. Within a few years the number of letters posted each year rose sharply, because ordinary families could at last afford to write to relatives who had moved away. Businesses, too, used the service to advertise and send bills.

D. The growth of the railways made the system faster. Mail was sorted on moving trains, so that a letter posted in the afternoon could be delivered the next morning in a distant city. For many people, the arrival of the postman became the highlight of the day.

E. Today, fewer people write letters, but the postal service is far from finished. Online shopping has created a huge demand for parcel delivery, and postal companies are investing in vans, lockers and tracking systems. In this way an institution that began with the stamp is adapting to a new century.""", limit="one", what="sentences", minutes=20),
    ],
    "writing": [
        writing_part(1, "The table shows the number of international visitors (in thousands) to three cities in 2000, 2010 and 2020. Summarise the information by selecting and reporting the main features, and make comparisons where relevant.",
                     "City       2000   2010   2020\nAlmaton     520    980   1,450\nBrenford   1,200  1,150    900\nCorvale      300    640    1,100"),
        writing_part(2, "More and more people work from home. Do the advantages of this trend outweigh the disadvantages?"),
    ],
    "speaking": speaking_parts(
        ["Do you live in a house or an apartment? What do you like about it?", "What do you usually do in the evenings?", "Do you enjoy cooking? Why or why not?", "What sort of weather do you like best?"],
        "Describe a skill you would like to learn.\nYou should say: what it is, why you want to learn it, how you would learn it, and explain how it would help you.",
        ["Why do some people learn new skills more quickly than others?", "Is it better to learn a skill from a teacher or by yourself?", "How important is it for adults to keep learning throughout their lives?"]),
}

# ---------------- SET 4 ----------------
S4_LA = """Receptionist: Good afternoon, Grand Meridian Hotel, conference department.
Caller: Hello. I'm organising a one-day training conference and I'd like to ask about your rooms.
Receptionist: Certainly. May I take your name?
Caller: Daniel Okafor. O, K, A, F, O, R.
Receptionist: Thank you, Mr Okafor. How many people are you expecting?
Caller: About eighty.
Receptionist: Then the Garden Room would be suitable. It seats up to ninety and has its own entrance.
Caller: What date are you thinking of?
Caller: Well, we're planning the conference for the twelfth of November.
Receptionist: That date is free. The room costs four hundred and fifty pounds for the day.
Caller: Does that include equipment?
Receptionist: A projector and a microphone are included. If you need a laptop, there's an extra charge of thirty pounds.
Caller: And food?
Receptionist: Lunch is twelve pounds per person, and coffee is served in the morning and afternoon at no extra cost.
Caller: Is there parking?
Receptionist: Yes, free for guests in the car park behind the hotel. I'll send you the details by email."""
S4_LB = """Speaker: Today I want to talk about plastic recycling, and why it is more complicated than most people think.
Plastic is cheap, light and strong, which is why we use it for everything from bottles to car parts. The difficulty begins when it becomes waste. There are many different types, and they cannot be melted down together. Each bottle or container carries a small number in a triangle that shows which type it is, and sorting by type is the first stage of recycling.
The second stage is cleaning. Food and drink left in a container can ruin a whole batch, so recycling centres often reject items that have not been rinsed. That is one reason why only about a third of household plastic in this country is actually recycled.
Some types are easier than others. Clear drink bottles are the most valuable, and they are turned into new bottles or into fibres for clothing. Plastic bags, however, are often too thin for machines and are not accepted by many collection schemes.
What can individuals do? Firstly, buy products with less packaging. Secondly, choose refillable bottles. And thirdly, check the symbols so that you place the right items in the right bin. These steps may seem small, but together they make a noticeable difference."""
SET4 = {
    "listening": [
        part("Section 1: Conference enquiry", "1-р хэсэг: Хурлын лавлагаа", [
            ("g", "Surname: ___", ["Okafor"], "O-K-A-F-O-R."), ("g", "Number of people: about ___", ["80", "eighty"], "About eighty."),
            ("g", "Room: the ___ Room", ["Garden"], "The Garden Room."), ("g", "Room seats up to ___", ["90", "ninety"], "Up to ninety."),
            ("g", "Date: ___ November", ["12th", "12", "twelfth", "the twelfth"], "The twelfth of November."), ("g", "Room cost: £___", ["450", "four hundred and fifty"], "Four hundred and fifty pounds."),
            ("g", "Included equipment: a projector and a ___", ["microphone"], "Projector and microphone."), ("g", "Laptop extra charge: £___", ["30", "thirty"], "Thirty pounds."),
            ("g", "Lunch: £___ per person", ["12", "twelve"], "Twelve pounds."), ("g", "Parking is behind the ___", ["hotel"], "In the car park behind the hotel."),
        ], script=S4_LA, minutes=8),
        part("Section 2: Plastic recycling", "2-р хэсэг: Хуванцар дахин боловсруулалт", [
            ("m", "Why is plastic hard to recycle?", ["It is too expensive", "There are many types that cannot be mixed", "It is very heavy"], "B", "Different types cannot be melted down together."),
            ("m", "The first stage of recycling is", ["cleaning", "sorting by type", "melting"], "B", "Sorting by type."),
            ("m", "About what share of household plastic is recycled?", ["a third", "a half", "two thirds"], "A", "About a third."),
            ("m", "Which items are most valuable?", ["plastic bags", "clear drink bottles", "food trays"], "B", "Clear drink bottles."),
            ("m", "Plastic bags are often not accepted because they are", ["too thin for machines", "too heavy", "too dirty"], "A", "Too thin for machines."),
            ("g", "A number in a ___ shows the type of plastic", ["triangle"], "Number in a triangle."),
            ("g", "Food left in a container can ruin a whole ___", ["batch"], "A whole batch."),
            ("g", "Recycled bottles can become ___ for clothing", ["fibres", "fibers"], "Fibres for clothing."),
            ("g", "Individuals should choose ___ bottles", ["refillable"], "Refillable bottles."),
            ("g", "Check the ___ to place items in the right bin", ["symbols"], "Check the symbols."),
        ], script=S4_LB, minutes=8),
    ],
    "reading": [
        part("Reading Passage 1: How birds find their way", "Унших эх 1: Шувууд замаа хэрхэн олдог вэ", [
            ("t", "Some birds fly thousands of kilometres each year.", "true", "Paragraph A."),
            ("t", "Young birds always travel with their parents.", "false", "Some make the first journey alone."),
            ("t", "Birds can sense the Earth's magnetic field.", "true", "Paragraph C."),
            ("t", "Cloudy weather has no effect on navigation.", "false", "Clouds make it harder to use the sun and stars."),
            ("t", "All migrating birds fly at night.", "not given", "Not stated."),
            ("m", "Paragraph B is mainly about", ["using the sun and stars", "using landmarks", "using smell"], "A", "Sun and stars."),
            ("m", "Paragraph C is mainly about", ["magnetic sense", "weather", "diet"], "A", "Magnetic field."),
            ("m", "What is the writer's main point in paragraph E?", ["Birds are in danger from bright cities", "Birds prefer cold climates", "Birds learn to sing in winter"], "A", "Lights confuse birds."),
            ("g", "Some birds use ___ such as rivers and coastlines.", ["landmarks"], "Landmarks."),
            ("g", "Bright city lights can ___ birds on migration.", ["confuse"], "Confuse."),
        ], passage="""How birds find their way

A. Every year, billions of birds travel between the places where they breed and the warmer regions where they spend the winter. Some, such as the Arctic tern, fly many thousands of kilometres, and they often return to exactly the same nest.

B. Scientists have discovered that birds use several methods to find their direction. Many species use the position of the sun during the day and the pattern of the stars at night. In experiments, birds kept in a planetarium turned to face the direction that the artificial stars indicated.

C. In addition, birds appear to possess a magnetic sense. Tiny structures in their eyes and beaks seem to respond to the Earth's magnetic field, which gives them a kind of built-in compass. This explains how they can keep to a course even when the sky is covered in cloud.

D. Experience also matters. Young birds that make their first journey alone must rely on inherited instinct, but older birds learn the route and use landmarks such as rivers, coastlines and mountain ranges. Some species travel in family groups so that the young can follow their parents.

E. Unfortunately, human activity makes the journey more dangerous. Bright city lights can confuse birds at night, and every year many collide with tall buildings. Several cities now switch off decorative lighting during the peak migration weeks, and the results have been encouraging.""", limit="one", what="sentences", minutes=20),
        part("Reading Passage 2: The value of free time", "Унших эх 2: Чөлөөт цагийн үнэ цэн", [
            ("y", "The writer believes that people today have more leisure time than in the past.", "no", "Many feel they have less."),
            ("y", "The writer thinks unstructured time helps creativity.", "yes", "Paragraph C."),
            ("y", "The writer says employers should ban emails after work.", "not given", "Only mentions some companies tried."),
            ("y", "The writer suggests that children need more organised activities.", "no", "They need time to play freely."),
            ("m", "Paragraph B is mainly about", ["why people feel busy", "how to plan a holiday", "the history of the weekend"], "A", "Feeling busy."),
            ("m", "In the trial, workers who stopped checking email at night", ["felt less stressed", "worked fewer hours", "earned more"], "A", "Less stressed."),
            ("m", "Which is the writer's recommendation?", ["Schedule free time like a meeting", "Avoid all technology", "Work longer hours"], "A", "Put free time in the diary."),
            ("g", "On their phones, people fill the gap with messages, news and ___.", ["games"], "Messages, news and games."),
            ("g", "Daydreaming allows the brain to make unexpected ___.", ["connections"], "Connections."),
            ("g", "Children need time for ___ play.", ["free", "unstructured"], "Free play."),
        ], passage="""The value of free time

A. Modern technology was supposed to give us more leisure. Washing machines, computers and online shopping have all saved time, yet many people today say that they feel busier than their grandparents did. Surveys in several countries show that more than half of adults believe they have too little free time.

B. One reason is that spare minutes no longer stay empty. Waiting for a bus or a meal, people take out their phones and fill the gap with messages, news and games. Work has also spread into the evening, because emails arrive at any hour. In one trial, a group of employees agreed to stop checking email after work, and after a month they reported feeling less stressed and sleeping better.

C. Psychologists argue that this constant activity has a cost. When the mind is allowed to wander, as it does during a walk or a shower, it makes unexpected connections between ideas. Many writers and scientists say that their best ideas came when they were doing nothing in particular.

D. The same is true for children. Researchers say that unstructured play, in which children invent their own games, helps them develop independence and creativity. Yet many children now have timetables full of organised lessons, leaving little time to play freely.

E. What can be done? Some experts suggest that people should treat free time in the same way as a meeting, by writing it in the diary and protecting it. Others recommend short periods without any screen. Neither idea is complicated, but both require the courage to say no.""", limit="one", what="sentences", minutes=20),
    ],
    "writing": [
        writing_part(1, "The diagram describes the stages in recycling glass bottles. Summarise the information by selecting and reporting the main features, and make comparisons where relevant.",
                     "Stage 1: Used bottles are collected from recycling banks.\nStage 2: Bottles are sorted by colour (clear, green, brown).\nStage 3: Caps and labels are removed and the glass is washed.\nStage 4: The glass is crushed into small pieces called cullet.\nStage 5: Cullet is mixed with sand and heated to a very high temperature.\nStage 6: The melted glass is shaped in moulds into new bottles.\nStage 7: New bottles are cooled, inspected and sent to producers."),
        writing_part(2, "Traffic congestion is a serious problem in many cities. What are the causes of this problem, and what measures can be taken to reduce it?"),
    ],
    "speaking": speaking_parts(
        ["What do you do in your free time?", "Do you prefer to read paper books or books on a screen?", "How do you usually get to work or school?", "Is there a hobby you would like to try?"],
        "Describe a time when you helped someone.\nYou should say: who you helped, what the problem was, what you did, and explain how you felt about it.",
        ["Why do some people find it hard to ask for help?", "Should schools teach children to help others?", "How has technology changed the way people help each other?"]),
}
TESTS = [make_test(n, sk, parts) for n, S in ((3, SET3), (4, SET4)) for sk, parts in S.items()]
