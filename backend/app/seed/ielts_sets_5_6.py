"""IELTS practice sets 5 and 6 (original texts)."""
from app.seed.ielts_sets_lib import make_test, part, speaking_parts, writing_part

# ---------------- SET 5 ----------------
S5_LA = """Coordinator: Hello, Eastside Food Bank, Jenny speaking.
Caller: Hi, I saw your poster and I'd like to volunteer.
Coordinator: That's wonderful. Can I have your name?
Caller: Samuel Adeyemi. A, D, E, Y, E, M, I.
Coordinator: Thank you, Samuel. Are you free in the daytime?
Caller: Mostly in the mornings, because I work in the afternoons.
Coordinator: We need people on Tuesdays and Fridays from nine until twelve to sort the donations.
Caller: Tuesdays would suit me. What does the work involve?
Coordinator: You'd check the dates on tins and packets and put them into boxes. Each box goes to a family, with enough food for one week.
Caller: Do I need any special training?
Coordinator: There's a one-hour induction on your first day, and you must wear closed shoes. We provide an apron.
Caller: How many volunteers are there?
Coordinator: About thirty at the moment, but we'd like forty before winter.
Caller: And where do I come?
Coordinator: The building is behind the sports centre, on Birch Lane. The entrance is at the back.
Caller: Great, I can start on the fifth of October."""
S5_LB = """Lecturer: In today's session I want to look at how we can improve our memory, because many students feel that they forget things too quickly.
First, it helps to understand that memory works in stages. Information is first held in short-term memory, which lasts for only a few seconds unless we pay attention. To keep it longer, we must move it into long-term memory, and this needs repetition and meaning.
One well-known technique is spaced repetition. Instead of studying a topic for five hours the night before an exam, you study it for one hour on five separate days. Research shows that this produces much better long-term results.
Another technique is to make connections. For example, if you are learning new vocabulary, put the words into sentences about your own life, or link each one to a picture in your mind.
The third idea is to test yourself. Reading notes again feels comfortable, but trying to recall the information without looking is much more effective. Many students find that using small cards, with a question on one side and the answer on the other, makes this easy.
Finally, remember that sleep and exercise both help memory. A short walk before a study session can improve concentration for about an hour."""
SET5 = {
    "listening": [
        part("Section 1: Volunteering at a food bank", "1-р хэсэг: Хоолны банкны сайн дурынхан", [
            ("g", "Surname: ___", ["Adeyemi"], "A-D-E-Y-E-M-I."), ("g", "Available in the ___", ["mornings", "morning"], "Mostly in the mornings."),
            ("g", "Volunteering days: Tuesdays and ___", ["Fridays", "Friday"], "Tuesdays and Fridays."), ("g", "Time: 9 a.m. to ___", ["12", "twelve", "noon", "12 noon"], "Nine until twelve."),
            ("g", "Task: check the ___ on tins and packets", ["dates"], "Check the dates."), ("g", "Each box feeds a family for one ___", ["week"], "Enough for one week."),
            ("g", "Induction lasts ___ hour(s)", ["1", "one"], "One-hour induction."), ("g", "Must wear closed ___", ["shoes"], "Closed shoes."),
            ("g", "The building is on ___ Lane", ["Birch"], "Birch Lane."), ("g", "Start date: ___ October", ["5th", "5", "fifth", "the fifth"], "The fifth of October."),
        ], script=S5_LA, minutes=8),
        part("Section 2: Improving your memory", "2-р хэсэг: Санах ойгоо сайжруулах", [
            ("m", "Short-term memory lasts", ["a few seconds", "a few hours", "a few days"], "A", "Only a few seconds."),
            ("m", "Spaced repetition means studying", ["for five hours at once", "for one hour on five different days", "only the night before"], "B", "One hour on five separate days."),
            ("m", "To learn new vocabulary you should", ["copy words many times", "put words into sentences about your life", "read them silently"], "B", "Link words to your life."),
            ("m", "Which method does the lecturer say is more effective?", ["rereading notes", "testing yourself", "highlighting"], "B", "Recall without looking."),
            ("m", "A short walk can improve concentration for about", ["ten minutes", "an hour", "a day"], "B", "About an hour."),
            ("g", "Information must move into ___ memory to last", ["long-term", "long term"], "Into long-term memory."),
            ("g", "Long-term memory needs repetition and ___", ["meaning"], "Repetition and meaning."),
            ("g", "You can make connections by linking a word to a ___ in your mind", ["picture"], "A picture in your mind."),
            ("g", "Small ___ with a question on one side help self-testing", ["cards"], "Small cards."),
            ("g", "Sleep and ___ both help memory", ["exercise"], "Sleep and exercise."),
        ], script=S5_LB, minutes=8),
    ],
    "reading": [
        part("Reading Passage 1: The problem of urban noise", "Унших эх 1: Хотын дуу чимээний асуудал", [
            ("t", "Noise is one of the most common complaints in cities.", "true", "Paragraph A."),
            ("t", "Traffic is the only source of urban noise.", "false", "Also construction and aircraft."),
            ("t", "Long exposure to noise may raise blood pressure.", "true", "Paragraph C."),
            ("t", "Noise barriers have been installed beside all motorways.", "false", "Only along some roads."),
            ("t", "Children are more affected by noise than adults.", "not given", "No comparison."),
            ("m", "What is the main idea of paragraph B?", ["sources of noise", "cures for noise", "noise laws"], "A", "Lists the sources."),
            ("m", "What is the main idea of paragraph D?", ["sources of noise", "ways of reducing noise", "noise laws"], "B", "Quiet road surfaces and barriers."),
            ("m", "The writer concludes that", ["noise is impossible to control", "planning can make cities quieter", "people should move away"], "B", "Planning helps."),
            ("g", "Noise at night can make it difficult to ___.", ["sleep"], "Sleep."),
            ("g", "Some cities have introduced quiet ___ for residents.", ["zones"], "Quiet zones."),
        ], passage="""The problem of urban noise

A. Ask residents of almost any large city what they dislike about living there, and noise comes high on the list. Unlike litter or pollution, it cannot be seen, yet it affects the quality of daily life in ways that many people do not realise.

B. The sources are many. Road traffic is the most obvious, but construction sites, aircraft, trains, and even air-conditioning units add to the constant background sound. In some districts, noisy bars and restaurants are an additional cause of complaint at night.

C. Researchers have linked long exposure to loud noise with poor health. People who live beside busy roads are more likely to have trouble sleeping, and some studies suggest that they also have higher blood pressure. Even when the sound does not wake a sleeper, it can disturb the quality of sleep.

D. Solutions exist. Quiet road surfaces can reduce traffic noise noticeably, and barriers built along some roads protect nearby homes. Planners can also keep houses away from railways, or place shops and offices between the noisy road and the quiet streets behind. A few cities have introduced quiet zones in which noisy activities are restricted.

E. These measures cost money, but the writer argues that the benefits to health and happiness justify the expense. With careful planning, cities can become much more pleasant places to live.""", limit="one", what="sentences", minutes=20),
        part("Reading Passage 2: The rise of electric vehicles", "Унших эх 2: Цахилгаан тээврийн хэрэгслийн өсөлт", [
            ("y", "The writer believes electric cars are better for the environment in every case.", "no", "Depends on how electricity is produced."),
            ("y", "The writer thinks charging points are not yet widespread enough.", "yes", "Paragraph C."),
            ("y", "The writer says that all petrol cars should be banned immediately.", "not given", "No such claim."),
            ("y", "The writer feels that battery recycling is an important issue.", "yes", "Paragraph D."),
            ("m", "Paragraph B is mainly about", ["lower running costs", "the history of the car", "noise"], "A", "Cheaper to run."),
            ("m", "What prevents many people from buying an electric car?", ["the purchase price", "the colour choice", "the lack of seats"], "A", "Higher purchase price."),
            ("m", "In the writer's view the future of electric cars depends on", ["fashion", "infrastructure and clean electricity", "fuel taxes only"], "B", "Charging points and clean power."),
            ("g", "Electric motors have fewer moving ___ than petrol engines.", ["parts"], "Fewer moving parts."),
            ("g", "Owners can often charge their car at ___ overnight.", ["home"], "At home."),
            ("g", "Old batteries contain valuable ___.", ["metals", "materials"], "Valuable metals."),
        ], passage="""The rise of electric vehicles

A. Not long ago, electric cars were a curiosity. Today they are a common sight on the roads of many countries, and several manufacturers have announced that they will stop producing petrol engines within the next two decades.

B. One attraction is the low cost of running them. Electric motors have fewer moving parts than petrol engines, so they need less maintenance, and electricity is generally cheaper than fuel per kilometre. Many owners also enjoy charging their car at home overnight and starting each day with a full battery.

C. Nevertheless, obstacles remain. The purchase price of an electric car is still higher than that of a similar petrol model, which puts it out of reach for many families. In addition, public charging points are not yet widespread, especially outside big cities, and charging can take much longer than filling a tank.

D. Environmental benefits are real but not automatic. An electric car produces no exhaust, which improves air quality in towns, but its overall impact depends on how the electricity is made. If the power comes from coal, the advantage is smaller. There is also the question of batteries, which contain valuable metals that must be recycled rather than thrown away.

E. In conclusion, the future of the electric car will depend on whether governments and companies build enough charging points and clean sources of electricity. The technology itself is no longer the main problem.""", limit="one", what="sentences", minutes=20),
    ],
    "writing": [
        writing_part(1, "The table shows the percentage of a typical household's monthly spending on five categories in 2005 and 2025. Summarise the information by selecting and reporting the main features, and make comparisons where relevant.",
                     "Category        2005   2025\nHousing          28     35\nFood             25     18\nTransport        15     14\nEntertainment    10     12\nHealthcare        7     11"),
        writing_part(2, "Some people think that children should start learning a second language at primary school, while others believe it is better to wait until secondary school. Discuss both views and give your own opinion."),
    ],
    "speaking": speaking_parts(
        ["What is your favourite season of the year?", "Do you enjoy shopping? Why or why not?", "How do you usually spend your birthday?", "What kind of films do you like to watch?"],
        "Describe a book or film that made a strong impression on you.\nYou should say: what it was, when you read or watched it, what it was about, and explain why it made a strong impression on you.",
        ["Why do people enjoy stories so much?", "Do you think films and books influence the way people behave?", "Will people read fewer books in the future?"]),
}

# ---------------- SET 6 ----------------
S6_LA = """Agent: Good morning, Parkview Rentals.
Caller: Hello, I'm looking for a flat to rent near the city centre.
Agent: I'm sure we can help. Could I take your name?
Caller: Leila Haddad. H, A, D, D, A, D.
Agent: Thank you, Ms Haddad. How many bedrooms do you need?
Caller: Two, please. I'll be sharing with a friend.
Agent: What is your budget?
Caller: Around nine hundred pounds a month.
Agent: We have a flat on Elm Street for eight hundred and fifty. It's on the third floor and has a balcony.
Caller: Is there a lift?
Agent: No, but there is secure storage for bicycles in the basement.
Caller: Are bills included?
Agent: Water is included. Electricity and the internet are not.
Caller: What about the deposit?
Agent: One month's rent, and you'd also pay a small agency fee of seventy-five pounds.
Caller: When could we see it?
Agent: On Thursday at four thirty. Please bring your passport and a letter from your employer."""
S6_LB = """Speaker: Today I'd like to explain how solar panels can be used to power an ordinary home, and what you need to consider before installing them.
A solar panel is made of cells that turn sunlight into electricity. Contrary to what many people think, the panels do not need hot weather. They work best on bright days, and some cold, clear days are better than warm, cloudy ones.
The cost has fallen dramatically. A typical system for a family house now costs around one third of what it did fifteen years ago, and most households recover the investment in eight to ten years.
There are a few practical points. First, the roof should face south if possible, and it must be strong enough to carry the panels. Second, shade from trees or nearby buildings reduces the output, so you should check where shadows fall during the day. Third, panels produce electricity only in daylight, so many people add a battery to store the extra power for the evening.
Many governments help by buying back surplus electricity. In some cases a household can sell enough power to cover its winter bills. Finally, panels need very little care: rain does most of the cleaning, and a check once a year is normally enough."""
SET6 = {
    "listening": [
        part("Section 1: Renting a flat", "1-р хэсэг: Байр түрээслэх", [
            ("g", "Surname: ___", ["Haddad"], "H-A-D-D-A-D."), ("g", "Number of bedrooms: ___", ["2", "two"], "Two bedrooms."),
            ("g", "Budget: about £___ a month", ["900", "nine hundred"], "About nine hundred."), ("g", "Flat on ___ Street", ["Elm"], "Elm Street."),
            ("g", "Rent: £___", ["850", "eight hundred and fifty"], "Eight hundred and fifty."), ("g", "Floor: the ___ floor", ["third", "3rd"], "Third floor."),
            ("g", "Secure storage for ___ in the basement", ["bicycles", "bikes"], "Secure storage for bicycles."), ("g", "Included in the rent: ___", ["water"], "Water is included."),
            ("g", "Agency fee: £___", ["75", "seventy-five", "seventy five"], "Seventy-five pounds."), ("g", "Viewing on Thursday at ___", ["4.30", "4:30", "four thirty", "half past four", "16:30"], "Four thirty."),
        ], script=S6_LA, minutes=8),
        part("Section 2: Solar panels at home", "2-р хэсэг: Гэрийн нарны хавтан", [
            ("m", "Solar panels work best", ["only in hot weather", "on bright days", "at night"], "B", "Best on bright days."),
            ("m", "Compared with fifteen years ago, a system now costs about", ["one third", "one half", "twice as much"], "A", "One third."),
            ("m", "The investment is usually recovered in", ["two to three years", "eight to ten years", "twenty years"], "B", "Eight to ten years."),
            ("m", "Which direction should the roof face?", ["north", "south", "west"], "B", "South if possible."),
            ("m", "Panels need", ["very little care", "weekly cleaning", "yearly replacement"], "A", "Very little care."),
            ("g", "Solar panels are made of ___ that turn sunlight into electricity", ["cells"], "Cells."),
            ("g", "___ from trees reduces the output", ["shade"], "Shade."),
            ("g", "Many people add a ___ to store extra power", ["battery"], "A battery."),
            ("g", "Governments may buy back ___ electricity", ["surplus", "extra"], "Surplus electricity."),
            ("g", "___ does most of the cleaning", ["rain"], "Rain."),
        ], script=S6_LB, minutes=8),
    ],
    "reading": [
        part("Reading Passage 1: Trade routes of the ancient world", "Унших эх 1: Эртний ертөнцийн худалдааны замууд", [
            ("t", "Ancient traders carried goods over long distances.", "true", "Paragraph A."),
            ("t", "Silk was produced in the region where it was most often sold.", "false", "It travelled from far away."),
            ("t", "Caravans often travelled in large groups for safety.", "true", "Paragraph C."),
            ("t", "Trade routes were controlled by a single government.", "false", "Many rulers."),
            ("t", "Salt was more valuable than gold in every region.", "not given", "Not stated."),
            ("m", "Paragraph B mainly describes", ["goods that were traded", "dangers of travel", "ship design"], "A", "Silk, spices, metals."),
            ("m", "Paragraph D is mainly about", ["new ideas spreading along the routes", "rules about prices", "how maps were made"], "A", "Ideas and religions travelled."),
            ("m", "The writer suggests that trade routes", ["changed more than goods", "had little effect", "were quickly forgotten"], "A", "They spread ideas and culture."),
            ("g", "Merchants often travelled in ___ for safety.", ["caravans", "groups"], "Caravans."),
            ("g", "Inns along the route offered food and ___ to travellers.", ["shelter", "rest"], "Food and shelter."),
        ], passage="""Trade routes of the ancient world

A. Long before the invention of the railway, merchants were already carrying goods over thousands of kilometres. A network of roads and sea lanes linked distant regions, and a product made in one place might be sold to a customer who had never heard of its origin.

B. The most famous goods were silk, spices and metals. Silk was made in one part of the world and prized in another, so it passed through the hands of many traders, each adding to the price. Spices were used to preserve and flavour food, and valuable stones and metals were carried in small, heavy bundles.

C. The journey was dangerous. Merchants travelled in caravans, which gave protection against thieves and made it easier to share the cost of guides and animals. Along the way they stopped at inns that offered food and shelter, and the towns that grew around these stops often became rich.

D. Goods were not the only things to travel. Religions, languages, inventions and stories moved along the same roads, because merchants talked to the people they met. In this way, ideas such as new farming methods or ways of counting reached places that had never seen the traders' homelands.

E. The writer concludes that the great trade routes should be seen not simply as commercial paths, but as channels through which different civilisations learned from one another.""", limit="one", what="sentences", minutes=20),
        part("Reading Passage 2: The myth of multitasking", "Унших эх 2: Олон ажлыг зэрэг хийх тухай домог", [
            ("y", "The writer believes that most people can do two demanding tasks at the same time.", "no", "The brain switches between tasks."),
            ("y", "The writer says switching between tasks wastes time.", "yes", "Paragraph C."),
            ("y", "The writer thinks that listening to music always damages concentration.", "not given", "Not mentioned."),
            ("y", "The writer recommends doing one task at a time.", "yes", "Paragraph E."),
            ("m", "Paragraph B is mainly about", ["what the experiments showed", "why people like gadgets", "how to organise a desk"], "A", "Experiments show errors."),
            ("m", "Compared with single-taskers, people who switched tasks", ["made more mistakes", "finished sooner", "enjoyed it more"], "A", "More mistakes."),
            ("m", "Which activity can be combined safely with another task?", ["a simple, automatic one such as walking", "writing an essay", "driving in traffic"], "A", "Automatic tasks."),
            ("g", "The brain does not really do two tasks at once; it ___ between them.", ["switches"], "Switches."),
            ("g", "Each switch causes a short ___ in attention.", ["delay", "loss"], "Delay."),
            ("g", "Turning off ___ can help people concentrate.", ["notifications"], "Notifications."),
        ], passage="""The myth of multitasking

A. Many people are proud of being able to answer emails while talking on the phone, or to study while watching a series. They call this multitasking and consider it a useful skill. Psychologists, however, doubt that it exists in the way most people imagine.

B. In a typical experiment, volunteers were asked to complete two demanding tasks, such as solving problems and answering questions, either one after the other or alternating between them. Those who alternated finished later and made more mistakes. The conclusion was that the brain does not really do two things at once; it switches between them very quickly.

C. Each switch has a cost. After turning to a new task, a person needs a short moment to recall where they stopped and what to do next, and this delay in attention adds up over a day. Some studies estimate that frequent interruptions can reduce productivity by as much as a third.

D. There are exceptions. Simple, automatic activities, such as walking or folding clothes, can be combined with listening or talking because they do not demand much attention. The trouble starts when both tasks need careful thought.

E. For those who want to work better, the advice is simple. Do one demanding task at a time, put the phone out of reach, and turn off notifications for a fixed period. Many people who try this find that they finish earlier and feel less tired.""", limit="one", what="sentences", minutes=20),
    ],
    "writing": [
        writing_part(1, "The table shows the percentage of workers employed in four sectors in one country in 1990, 2005 and 2020. Summarise the information by selecting and reporting the main features, and make comparisons where relevant.",
                     "Sector          1990   2005   2020\nAgriculture       30     18      8\nManufacturing     28     25     16\nServices          38     52     70\nConstruction       4      5      6"),
        writing_part(2, "Some people prefer to live in a big city, while others prefer to live in the countryside. Discuss both views and give your own opinion."),
    ],
    "speaking": speaking_parts(
        ["Tell me about the area where you live.", "Do you prefer to spend time with friends or with family?", "How important is it for you to be on time?", "What do you like to eat for breakfast?"],
        "Describe a piece of technology you use every day.\nYou should say: what it is, how often you use it, what you use it for, and explain why it is important to you.",
        ["How has technology changed the way people work?", "Do you think people depend too much on technology?", "What will be the most important invention of the next twenty years?"]),
}
TESTS = [make_test(n, sk, parts) for n, S in ((5, SET5), (6, SET6)) for sk, parts in S.items()]
