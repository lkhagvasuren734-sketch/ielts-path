"""Level test content (own text). Three variants; the service picks a different one each time a student takes the test.
Every skill part is ordered A1 -> C2 with two questions per level, so one lucky guess cannot raise a level.
Question: (prompt, options, answer, why). A question with options=None is a gap: `answer` is the accepted answer(s)."""

LEVELS = ["A1", "A2", "B1", "B2", "C1", "C2"]


def Q(prompt, options, answer, why):
    return dict(prompt=prompt, options=options, answer=answer, why=why)


READING = [  # variant -> list of (level, text, [questions])
    [   # variant 1: rooms, clubs, travel, work
        ("A1", "Hello! My name is Ben. I am twelve. I live in a small flat with my mother and my sister. I like football. I play football on Saturday.",
         [Q("How old is Ben?", ["ten", "twelve", "fifteen"], "twelve", "The text says: I am twelve."),
          Q("When does Ben play football?", ["on Saturday", "on Monday", "every day"], "on Saturday", "The text says: I play football on Saturday.")]),
        ("A2", "Dear Anna, thank you for your email. Our class trip to the museum is on Thursday. We meet at the school gate at half past eight, and the bus leaves at nine. "
               "Please bring a packed lunch and a bottle of water. Do not bring your phone, because we can't take photos inside. See you on Thursday! Mr Green",
         [Q("What time does the bus leave?", ["8:30", "9:00", "9:30"], "9:00", "They meet at 8:30, but the bus leaves at nine."),
          Q("What must students NOT bring?", ["a lunch", "water", "a phone"], "a phone", "Phones are not allowed because photos are not permitted inside.")]),
        ("B1", "Hotel Riverside has some news for guests. From next month, breakfast will be served from 6.30 instead of 7.00, so early travellers can eat before their trains. "
               "However, the swimming pool will close for repairs from the 3rd to the 14th. Guests who booked a room with pool access can ask for a 15 per cent discount. "
               "To receive it, please speak to the reception desk before you check out.",
         [Q("Why is breakfast starting earlier?", ["The pool is closed.", "Travellers need to catch trains.", "The hotel has more guests."], "Travellers need to catch trains.", "The text says early travellers can eat before their trains."),
          Q("How can guests get the discount?", ["by asking at reception", "by booking online", "by paying in cash"], "by asking at reception", "They must speak to the reception desk before they check out.")]),
        ("B2", "A school has asked families to book a hall for a charity evening. At first the organiser, Ms Hale, expected about 30 guests, so she reserved a small room. "
               "After the invitations went out, so many parents replied that she revised her estimate, and by the end of the week the number had risen to 35. "
               "The caretaker warned that the room could hold only 32 people safely, so the event was moved to the library, which is larger but has no stage. "
               "Ms Hale decided that a stage was less important than comfort.",
         [Q("How many guests did Ms Hale finally expect?", ["30", "32", "35"], "35", "She first expected 30, but the number rose to 35 by the end of the week."),
          Q("Why was the event moved to the library?", ["The room was unsafe for so many people.", "The library has a stage.", "The caretaker was ill."], "The room was unsafe for so many people.", "The small room held only 32 people safely, fewer than 35.")]),
        ("C1", "Although the town's museum attracts far fewer visitors than it did a decade ago, its director insists that falling numbers are not the whole story. "
               "Admissions, she argues, measure only one kind of engagement: the school workshops, online archive and travelling exhibitions that now reach many thousands more people are hardly captured by a turnstile count. "
               "Critics reply that these activities are expensive and that the council, which funds the museum, cannot be expected to subsidise indefinitely a service whose core audience is shrinking.",
         [Q("What is the director's main argument?", ["Visitor numbers do not show the museum's full impact.", "The museum should charge more.", "The council should close the museum."], "Visitor numbers do not show the museum's full impact.", "She says admissions measure only one kind of engagement."),
          Q("What concern do the critics raise?", ["The new activities cost a lot while the core audience falls.", "The museum is too crowded.", "The online archive is out of date."], "The new activities cost a lot while the core audience falls.", "They say the activities are expensive and the council cannot subsidise a shrinking service.")]),
        ("C2", "The claim that a language 'shapes' its speakers' thoughts has, in its strong form, long been abandoned; what survives is subtler. Experiments suggest that habitual distinctions in grammar, such as obligatory marking of evidentiality, "
               "may nudge attention without determining what can be thought. Whether such effects are robust enough to bear the weight that popular writers place upon them remains, to put it mildly, contested, since many replications have produced equivocal results.",
         [Q("What does the writer say about the strong version of the claim?", ["It has long been given up.", "It has been proved.", "It is newly proposed."], "It has long been given up.", "The text says the strong form has long been abandoned."),
          Q("What is the writer's attitude to popular claims about language and thought?", ["cautious and sceptical", "enthusiastic", "indifferent"], "cautious and sceptical", "The writer says the effects are contested and replications equivocal.")]),
    ],
    [   # variant 2: shop, clinic, gym, travel, housing
        ("A1", "This is my room. It is small. There is a bed, a desk and a lamp. My books are on the desk. My cat sleeps on the bed. I like my room.",
         [Q("Where are the books?", ["on the desk", "on the bed", "on the lamp"], "on the desk", "The text says: My books are on the desk."),
          Q("What sleeps on the bed?", ["a dog", "a cat", "a brother"], "a cat", "The text says: My cat sleeps on the bed.")]),
        ("A2", "The new gym opens on Monday. It is open from six in the morning until ten at night. A month costs forty thousand tugrik, but students pay only thirty thousand. "
               "There are classes for yoga and dancing, and every class is free for members. Towels are not free, so please bring your own.",
         [Q("How much do students pay for a month?", ["40,000", "30,000", "10,000"], "30,000", "The normal price is 40,000, but students pay 30,000."),
          Q("What should members bring?", ["a towel", "a ticket", "a lock"], "a towel", "The text says towels are not free, so members should bring their own.")]),
        ("B1", "Dr Evans' clinic is changing its opening hours. Until now the clinic opened at eight, but from next week it will open at seven on Tuesdays and Thursdays to help people who start work early. "
               "On Fridays it will close at three instead of five. Patients who already have an appointment on a Friday afternoon will be contacted by phone. "
               "Emergencies will still be seen at any time, so please do not wait if you feel seriously ill.",
         [Q("Why will the clinic open earlier on two days?", ["to help people who start work early", "because it is closing on Fridays", "because there are fewer patients"], "to help people who start work early", "The text says the change is to help people who start work early."),
          Q("What will happen to Friday afternoon appointments?", ["Patients will be called.", "They will be cancelled for good.", "They will move to Tuesday."], "Patients will be called.", "Patients with Friday afternoon appointments will be contacted by phone.")]),
        ("B2", "The travel company originally advertised the trip as a seven-day tour, but after several complaints it was shortened to five days with a lower price. "
               "Customers who had paid the full price were offered either a refund of the difference or a free night in the capital. "
               "Although most chose the refund, the manager admitted that the company should have checked the schedule more carefully before it published the brochure.",
         [Q("What did customers who had paid the full price receive?", ["a refund or a free night", "a free tour", "a new brochure"], "a refund or a free night", "They were offered a refund of the difference or a free night."),
          Q("What did the manager admit?", ["The schedule should have been checked earlier.", "The price was too low.", "The trip was cancelled."], "The schedule should have been checked earlier.", "He said the company should have checked the schedule before publishing the brochure.")]),
        ("C1", "Proponents of the four-day working week point to trials in which productivity held steady while absenteeism fell, and they conclude that shorter hours are an unalloyed benefit. "
               "Yet the trials were voluntary, and the firms that volunteered were, by definition, those best placed to cope with the change. "
               "It would therefore be rash to assume that the results can be generalised to sectors, such as healthcare, where output is tied directly to hours worked.",
         [Q("What weakness in the trials does the writer point out?", ["Only firms that were ready to try it took part.", "They lasted too long.", "They were too expensive."], "Only firms that were ready to try it took part.", "The firms that volunteered were those best placed to cope."),
          Q("According to the writer, where might the results not apply?", ["in healthcare", "in offices", "in schools"], "in healthcare", "Healthcare is the example given where output depends directly on hours.")]),
        ("C2", "It is a commonplace that translators are, at best, invisible; the finest translation, we are told, reads as though it had been written in the target language. "
               "This ideal, however, presupposes a transparency that no text possesses: every choice of register, rhythm or idiom imposes an interpretation, and the pretence that none was made merely disguises the translator's decisions. "
               "A more honest practice would acknowledge them, even at the cost of the fluency readers have been taught to expect.",
         [Q("What does the writer say about the ideal of an 'invisible' translator?", ["It assumes a transparency texts do not have.", "It is easy to achieve.", "It is a recent idea."], "It assumes a transparency texts do not have.", "The text says the ideal presupposes a transparency no text possesses."),
          Q("What does the writer suggest translators should do?", ["acknowledge their decisions", "hide their choices better", "avoid idioms"], "acknowledge their decisions", "A more honest practice would acknowledge the translator's decisions.")]),
    ],
    [   # variant 3: market, library, hostel, festival, research
        ("A1", "I get up at seven. I have breakfast at half past seven: bread and tea. I go to school by bus. School starts at eight. I come home at four.",
         [Q("What does the writer have for breakfast?", ["bread and tea", "rice and milk", "eggs and juice"], "bread and tea", "The text says: bread and tea."),
          Q("How does the writer go to school?", ["by bus", "on foot", "by car"], "by bus", "The text says: I go to school by bus.")]),
        ("A2", "The city library is moving to a new building on Park Road. The old library will close on Friday the 12th, and the new one will open on Monday the 22nd. "
               "During the ten days between, you can still return books at the Town Hall, but you cannot borrow any. The new library will have a café and a reading room for children.",
         [Q("When will the new library open?", ["the 12th", "the 22nd", "the 10th"], "the 22nd", "The old library closes on the 12th and the new one opens on Monday the 22nd."),
          Q("What can you do at the Town Hall during the move?", ["return books", "borrow books", "have coffee"], "return books", "You can return books there but cannot borrow.")]),
        ("B1", "Tom and Jess wanted a cheap holiday, so they booked a hostel instead of a hotel. The room was smaller than they had hoped, and they had to share a bathroom, but the staff were friendly and the kitchen was free to use. "
              "By the third day they had met other travellers who recommended a small restaurant nobody had mentioned in the guidebook. They went there twice, and both agreed it was the best meal of the trip.",
         [Q("What did Tom and Jess dislike about the hostel?", ["the small room and shared bathroom", "the unfriendly staff", "the price"], "the small room and shared bathroom", "The room was smaller than hoped and they shared a bathroom."),
          Q("How did they find the restaurant?", ["Other travellers told them.", "It was in the guidebook.", "The staff cooked there."], "Other travellers told them.", "Other travellers recommended it; the guidebook did not mention it.")]),
        ("B2", "Initially the festival committee planned to hold the opening concert outdoors, but forecasts of heavy rain led them to book the town theatre. "
               "Ticket sales were strong, and the theatre sold out within a day, so the committee arranged a second performance for the following evening. "
               "Unfortunately, the lead singer then caught a cold, and although she insisted on performing the first night, the second concert was replaced by a recording of the rehearsal.",
         [Q("Why was the theatre booked?", ["Heavy rain was forecast.", "The singer asked for it.", "Outdoor tickets sold badly."], "Heavy rain was forecast.", "The forecast of heavy rain led the committee to book the theatre."),
          Q("What happened to the second concert?", ["It was replaced by a recording.", "It was cancelled and refunded.", "It was moved outdoors."], "It was replaced by a recording.", "The singer caught a cold, so a rehearsal recording replaced the second concert.")]),
        ("C1", "The researchers had anticipated that participants given a financial incentive would perform better on the memory task. In the event, the reverse proved true: those offered money recalled fewer items than the control group. "
               "The authors speculate that the incentive increased anxiety, which in turn impaired concentration, though they concede that their sample was small and drawn exclusively from students, which limits what can safely be inferred.",
         [Q("What did the study find?", ["Paid participants remembered less.", "Paid participants remembered more.", "There was no difference."], "Paid participants remembered less.", "Those offered money recalled fewer items than the control group."),
          Q("Why are the authors cautious?", ["The sample was small and only students.", "The task was too easy.", "The money was too little."], "The sample was small and only students.", "They concede that the sample was small and made up only of students.")]),
        ("C2", "That the novel's narrator is unreliable is a critical commonplace; less often remarked is how the book trains us to distrust him. Early on, his confident assertions are corroborated by other characters, lulling the reader into trust. "
               "Only gradually do small discrepancies accumulate, so that, by the time the central deception is revealed, the reader has in effect already begun to suspect it, a structure that makes the disclosure less a shock than a confirmation.",
         [Q("According to the writer, how does the novel make us distrust the narrator?", ["by letting small discrepancies build up gradually", "by having him confess early", "by changing narrators"], "by letting small discrepancies build up gradually", "Small discrepancies accumulate over time."),
          Q("What effect does the final revelation have?", ["It confirms an existing suspicion.", "It is a complete surprise.", "It changes the ending."], "It confirms an existing suspicion.", "The reader has already begun to suspect it, so the revelation is a confirmation.")]),
    ],
]

LISTENING = [  # variant -> list of (level, script, [questions])
    [
        ("A1", "Woman: Hello. How are you today? Man: I'm fine, thank you. Woman: What's your name? Man: My name is Paul. I'm from Canada. Woman: Nice to meet you, Paul.",
         [Q("Where is Paul from?", ["Canada", "Australia", "England"], "Canada", "Paul says: I'm from Canada."),
          Q("How is Paul today?", ["fine", "tired", "sad"], "fine", "Paul says: I'm fine, thank you.")]),
        ("A2", "Receptionist: Good morning, Sunrise Gym. Caller: Hello. I'd like to join, please. How much is it? Receptionist: A month is forty thousand, but there's a ten per cent discount if you pay for three months. "
               "Caller: OK. Can I come on Saturday? Receptionist: Yes, but on Saturdays we close early, at two o'clock.",
         [Q("When does the gym close on Saturday?", ["at two o'clock", "at ten o'clock", "at six o'clock"], "at two o'clock", "The receptionist says they close early at two on Saturdays."),
          Q("How can the caller get a discount?", ["by paying for three months", "by coming on Saturday", "by joining online"], "by paying for three months", "A ten per cent discount is given if you pay for three months.")]),
        ("B1", "Agent: So you'd like to book the hotel for three nights? Customer: Yes, from Friday. Actually, make it four nights, because my brother is joining me. Agent: Four nights, then. Would you like a double room or two singles? "
               "Customer: A double is fine; he'll sleep on the sofa bed. Agent: Breakfast is included, but parking costs ten pounds a day. Customer: I'll come by train, so I won't need it.",
         [Q("How many nights will the customer stay?", ["three", "four", "five"], "four", "He changes the booking from three nights to four."),
          Q("Why won't the customer pay for parking?", ["He will travel by train.", "Parking is free.", "He has a bicycle."], "He will travel by train.", "He says: I'll come by train, so I won't need it.")]),
        ("B2", "Organiser: How many people do you think will come to the party? Colleague: Last year it was about thirty, so let's book for that. Organiser: Hmm. I've just heard that two departments are joining us, so I'd say forty at least. "
               "Colleague: Then we need a bigger room. Organiser: The conference room holds forty-five, but the caterer needs final numbers a week before. Colleague: I'll send an email tomorrow and ask for replies by Monday.",
         [Q("What number of guests does the organiser decide to plan for?", ["30", "40", "45"], "40", "He changes the estimate from thirty to at least forty because two departments are joining."),
          Q("When must replies arrive?", ["by Monday", "by Friday", "next week"], "by Monday", "The colleague will ask for replies by Monday.")]),
        ("C1", "Presenter: Dr Moreno, your study suggests that remote working doesn't harm productivity. Dr Moreno: Not on average, no, though I'd be cautious about the headline. The gains were concentrated in roles with clear, measurable outputs. "
               "Where tasks depend on spontaneous collaboration, performance dipped, and, interestingly, those same employees reported feeling more productive. Presenter: So perception and reality diverge? Dr Moreno: Precisely, which is why self-reporting alone can be misleading.",
         [Q("Where did remote working help most?", ["in roles with measurable outputs", "in teamwork roles", "in all jobs equally"], "in roles with measurable outputs", "The gains were concentrated in roles with clear, measurable outputs."),
          Q("What does Dr Moreno say about employees' feelings?", ["They felt more productive even when performance fell.", "They felt less productive.", "They had no opinion."], "They felt more productive even when performance fell.", "Employees whose performance dipped still said they felt more productive.")]),
        ("C2", "Critic: The novel's conceit, I'm afraid, rather outstays its welcome. Author: That's fair, though I'd argue the tedium is deliberate. Critic: Deliberate or not, a reader needs some relief. Author: Granted, but the relief, when it comes, is all the sharper for being withheld. "
              "Critic: I'm not persuaded. What persuades me more is the ending, which resists the tidy resolution one half expects. Author: I'm relieved you say so; my editor wanted me to tie everything up.",
         [Q("What does the author say about the tedium?", ["It is intentional.", "It is an accident.", "It was the editor's idea."], "It is intentional.", "The author says the tedium is deliberate."),
          Q("What does the critic admire?", ["the ending", "the beginning", "the characters"], "the ending", "The critic says the ending resists tidy resolution, which persuades him.")]),
    ],
    [
        ("A1", "Boy: Mum, where is my bag? Mum: It's under the table. Boy: Thanks. Where are my shoes? Mum: They're by the door. Boy: Oh, yes. I see them.",
         [Q("Where is the bag?", ["under the table", "on the chair", "in the car"], "under the table", "Mum says it is under the table."),
          Q("Where are the shoes?", ["by the door", "under the bed", "in the bag"], "by the door", "Mum says they are by the door.")]),
        ("A2", "Customer: Excuse me, how much is this jacket? Seller: It's eighty thousand, but it's twenty per cent off today. Customer: Do you have it in blue? Seller: I'm sorry, only in black and green. Customer: I'll take the green one, please.",
         [Q("Which colour does the customer buy?", ["green", "blue", "black"], "green", "Blue is not available; the customer takes the green one."),
          Q("What is special about today?", ["The jacket is 20% off.", "The shop is closed.", "The jacket is free."], "The jacket is 20% off.", "The seller says it is twenty per cent off today.")]),
        ("B1", "Mia: Are you free on Saturday? Dan: I was going to visit my aunt, but she's ill, so I'm free after all. Mia: Great! Shall we go to the lake? Dan: The forecast says rain in the afternoon, so let's go in the morning. "
              "Mia: Fine. I'll bring sandwiches if you bring the drinks. Dan: Deal. I'll pick you up at nine.",
         [Q("Why is Dan free on Saturday?", ["His aunt is ill, so he isn't visiting her.", "He cancelled work.", "He is going to the lake."], "His aunt is ill, so he isn't visiting her.", "He planned to visit his aunt, but she is ill."),
          Q("When will they go to the lake?", ["in the morning", "in the afternoon", "in the evening"], "in the morning", "Rain is forecast in the afternoon, so they go in the morning.")]),
        ("B2", "Tour guide: The museum opens at ten, so we'll meet outside at a quarter to. Tourist: Is it a long walk from the hotel? Guide: About fifteen minutes, but if it rains I'd take the tram, which stops right opposite. "
               "Tourist: And the ticket? Guide: Normally twelve pounds, though it was eight until last month. Students still pay half. Tourist: I'm a student, so six pounds, then. Guide: Exactly, just bring your card.",
         [Q("What time will they meet?", ["9:45", "10:00", "10:15"], "9:45", "The museum opens at ten and they meet a quarter to, which is 9:45."),
          Q("How much will the student pay?", ["£6", "£8", "£12"], "£6", "Students pay half of the current price of £12.")]),
        ("C1", "Lecturer: The standard view is that population growth drives deforestation, yet the data are less obliging. In several regions, forest cover has recovered even as populations have risen, chiefly because farming became more intensive and "
               "land was abandoned elsewhere. This is not to say that the pressure has gone; rather, that it has shifted. Student: So the simple equation doesn't hold? Lecturer: It holds in some places and fails in others, which is precisely why local conditions matter.",
         [Q("Why has forest cover recovered in some regions?", ["Farming became more intensive.", "Populations fell.", "Trees grow faster."], "Farming became more intensive.", "More intensive farming meant other land was abandoned and forest returned."),
          Q("What conclusion does the lecturer draw?", ["Local conditions matter.", "Population growth is irrelevant everywhere.", "The data are useless."], "Local conditions matter.", "The simple equation holds in some places and fails in others.")]),
        ("C2", "Interviewer: You've often said you distrust fluent prose. Poet: Not fluency as such, but ease, the sense that a sentence has arrived without resistance. If it came too readily, I tend to suspect it's saying what everyone already thinks. "
              "Interviewer: Yet your early poems are strikingly lucid. Poet: Lucid, yes, which is not the same as easy. I laboured over every line, though I take your point that the labour was meant to be invisible. Interviewer: And now? Poet: Now I'm less concerned with hiding it.",
         [Q("What does the poet distrust?", ["writing that comes too easily", "all fluent writers", "long poems"], "writing that comes too easily", "The poet distrusts ease, a sentence that arrives without resistance."),
          Q("How does the poet's attitude to showing effort now differ?", ["He is less concerned with hiding it.", "He hides it more.", "He no longer revises."], "He is less concerned with hiding it.", "He says he is now less concerned with hiding the labour.")]),
    ],
    [
        ("A1", "Girl: What do you like to eat? Boy: I like rice and chicken. Girl: I like pizza. Boy: Do you like fish? Girl: No, I don't.",
         [Q("What does the boy like?", ["rice and chicken", "pizza", "fish"], "rice and chicken", "The boy says: I like rice and chicken."),
          Q("Does the girl like fish?", ["No, she doesn't.", "Yes, she does.", "She doesn't say."], "No, she doesn't.", "The girl says: No, I don't.")]),
        ("A2", "Announcer: Attention, please. The train to Darkhan will leave from platform four, not platform two. It will leave at ten past three, ten minutes later than planned. Passengers should buy tickets before boarding.",
         [Q("Which platform does the train leave from?", ["platform four", "platform two", "platform ten"], "platform four", "The announcer says platform four, not platform two."),
          Q("What time does the train leave?", ["3:10", "3:00", "3:20"], "3:10", "It leaves at ten past three, ten minutes later than planned.")]),
        ("B1", "Landlord: The flat is quiet, and the rent is three hundred pounds a month. Tenant: Does that include bills? Landlord: Water, yes, but you pay for electricity. Tenant: Is it possible to have a cat? "
              "Landlord: Normally no, but I could make an exception if you pay a small deposit. Tenant: How much? Landlord: Fifty pounds. Tenant: That's fine. When can I move in? Landlord: The first of next month.",
         [Q("What does the rent include?", ["water", "electricity", "internet"], "water", "Water is included, but the tenant pays for electricity."),
          Q("What must the tenant pay to keep a cat?", ["a £50 deposit", "a higher rent", "nothing"], "a £50 deposit", "The landlord allows a cat for a small deposit of fifty pounds.")]),
        ("B2", "Man: I thought the exam started at nine, but I've just checked the notice and it says half past. Woman: Yes, they changed it last week because of the building work. Man: Then I needn't have rushed. "
               "Woman: You can take your ID in, but not your phone. Man: Right. And is the second paper on the same day? Woman: No, on the Thursday. Man: Then I'll revise for it tonight.",
         [Q("What time does the exam start?", ["9:00", "9:30", "10:30"], "9:30", "The man thought nine, but the notice says half past."),
          Q("When is the second paper?", ["on Thursday", "on the same day", "next month"], "on Thursday", "The woman says it is on the Thursday.")]),
        ("C1", "Guide: The abbey was founded in the twelfth century, though most of what you see dates from a rebuilding after the fire of 1431. The cloister, by contrast, survived intact, which is why scholars prize it. "
              "Visitor: Is the library original? Guide: Not in the sense you might imagine. The books were dispersed in the sixteenth century, and the present collection was assembled by a nineteenth-century donor.",
         [Q("Which part of the abbey survived the fire?", ["the cloister", "the church", "the library"], "the cloister", "The cloister survived intact."),
          Q("How was the present library collection formed?", ["It was assembled by a donor in the 1800s.", "It is the original collection.", "It was bought last year."], "It was assembled by a donor in the 1800s.", "The original books were dispersed; a nineteenth-century donor assembled the present one.")]),
        ("C2", "Economist: The paradox of thrift is often misread. It does not say that saving is bad; it says that when everyone tries to save at once, demand falls and incomes fall with it, leaving aggregate saving no higher, and perhaps lower. "
              "Host: So individual prudence can be collectively self-defeating. Economist: In a downturn, yes; in a boom the same behaviour is harmless and even helpful, which is why context, rather than the rule itself, does the explaining.",
         [Q("What does the economist say the paradox of thrift does NOT claim?", ["that saving is bad", "that demand can fall", "that incomes can fall"], "that saving is bad", "He says it does not claim that saving is bad."),
          Q("When can the same behaviour be harmless?", ["in a boom", "in a downturn", "never"], "in a boom", "In a boom the same behaviour is harmless and even helpful.")]),
    ],
]

WRITING = [
    dict(prompt="Write 80–120 words about a place you like to visit. Say where it is, what you do there, and why you like it.",
         prompt_mn="80–120 үгтэй бичнэ үү: таны очих дуртай газар. Хаана байдаг, тэнд юу хийдэг, яагаад таалагддаг вэ?", min_words=80),
    dict(prompt="Write 80–120 words about a person who has helped you. Say who the person is, how they helped you, and how you felt.",
         prompt_mn="80–120 үгтэй бичнэ үү: таньд тусалсан хүн. Хэн бэ, яаж тусалсан, та юу мэдэрсэн бэ?", min_words=80),
    dict(prompt="Write 80–120 words about a change you would like to make in your daily life. Explain what you would change and what the result would be.",
         prompt_mn="80–120 үгтэй бичнэ үү: өдөр тутмын амьдралдаа хийхийг хүсэж буй өөрчлөлт. Юуг өөрчлөх, ямар үр дүн гарах вэ?", min_words=80),
]

SPEAKING = [
    ["Introduce yourself: your name, where you live and what you do.", "Describe your daily routine. What do you do in the morning and in the evening?",
     "Talk about a trip you remember. Where did you go and what happened?"],
    ["Tell me about your family and your friends.", "What do you usually do at the weekend, and what would you like to do next weekend?",
     "Do you think technology makes life easier? Give reasons and examples."],
    ["Talk about your home town. What is it like?", "Describe a meal you enjoyed. Who was there and why was it special?",
     "What are the advantages and disadvantages of learning English online?"],
]
SPEAKING_MN = [
    ["Өөрийгөө танилцуулна уу: нэр, амьдардаг газар, юу хийдэг.", "Өдөр тутмын хуваарийгаа ярина уу. Өглөө, орой юу хийдэг вэ?", "Санаанд үлдсэн нэг аялалынхаа тухай ярина уу."],
    ["Гэр бүл, найзуудынхаа тухай ярина уу.", "Амралтын өдөр ихэвчлэн юу хийдэг вэ, ирэх амралтаар юу хийхийг хүсэж байна вэ?", "Технологи амьдралыг хөнгөлдөг гэж боддог уу? Шалтгаан, жишээ хэлнэ үү."],
    ["Төрсөн нутгийнхаа тухай ярина уу. Ямар газар вэ?", "Таалагдсан нэг хоолны тухай ярина уу. Хэн хамт байсан, яагаад онцгой байсан бэ?", "Англи хэлийг онлайнаар сурахын давуу, сул тал юу вэ?"],
]
