"""C1 reading lessons (own texts, ~110-140 words). One per unit slug."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

READINGS = {
    "c1-have-get": ("Getting things done",
        "Having moved to a new city, Narantuya soon realised that getting anything done took time. She had the locks changed, got the flat painted and had a new internet connection installed within a fortnight, "
        "but getting a bank account proved far harder. 'I got turned away twice,' she recalls, 'because I hadn't had my documents translated.' Eventually she got a colleague to help. "
        "'You wouldn't believe how much you can get done when you know the right person,' she laughs. She has since got used to the system and now has her post redirected, her laundry collected and her bills paid automatically.",
        [M("What did Narantuya find hardest?", ["getting a bank account", "painting the flat", "changing locks"], "getting a bank account"), M("Why was she turned away?", ["Her documents hadn't been translated.", "She was late.", "She had no passport."], "Her documents hadn't been translated."),
         TF("A colleague helped her.", "True"), M("What does she say about knowing the right person?", ["It makes things easier.", "It is unfair.", "It is expensive."], "It makes things easier."), G("She now has her bills ___ automatically.", "paid")]),
    "c1-discourse-markers": ("The remote-work debate",
        "Remote work has, on the whole, been a success. To begin with, employees save time on commuting. Furthermore, many report greater concentration at home. That said, not everyone is convinced. "
        "As a matter of fact, a recent survey found that young staff feel isolated; in other words, flexibility has a social cost. By the same token, managers worry about losing team spirit. "
        "Admittedly, technology has helped, but it cannot fully replace a chat at the coffee machine. All things considered, a hybrid model seems the most sensible compromise. "
        "As a result, a growing number of firms now ask staff to come in two or three days a week.",
        [M("What is a benefit of remote work?", ["saving commuting time", "higher pay", "shorter hours"], "saving commuting time"), M("Who feel isolated, according to the survey?", ["young staff", "managers", "customers"], "young staff"),
         TF("The writer thinks technology completely replaces office chat.", "False"), M("What compromise seems sensible?", ["a hybrid model", "full remote", "full office"], "a hybrid model"), G("'That ___, not everyone is convinced.'", "said")]),
    "c1-habits-would-will": ("My father's Sundays",
        "Every Sunday my father would get up at dawn and make tea for the whole family. He would sit by the window, reading the paper aloud, and we would pretend to listen. "
        "He will insist on telling the same jokes, and my mother will roll her eyes, but she would never stop him. He'd always bring home some small treat, which we'd share in the afternoon. "
        "My sister, who is forever losing her keys, would borrow his. 'She will lose them,' he'd say, shaking his head. These days he lives alone, yet he still gets up at dawn, "
        "and, as I'm told, he will often sit by the window with two cups of tea.",
        [M("What would the father do every Sunday?", ["make tea for the family", "go fishing", "sleep late"], "make tea for the family"), M("What does the father insist on doing?", ["telling the same jokes", "cooking", "singing"], "telling the same jokes"),
         TF("The father now lives with the whole family.", "False"), M("Who loses keys?", ["the sister", "the mother", "the father"], "the sister"), G("The father would always bring home a small ___.", "treat")]),
    "c1-pronouns-conjunctions": ("Choosing a university",
        "Whichever university you choose, you will probably find that its reputation matters less than the course itself. Whoever has studied abroad will tell you that no matter how impressive a campus looks, "
        "what counts is the teaching. Neither the fees nor the location should decide the matter on their own. Some students prefer a large university, whereas others thrive in a smaller one. "
        "Whatever your priorities, visit before you apply, so that you can judge for yourself. Provided that you have done your research, you are unlikely to regret your decision, "
        "unless, of course, your circumstances change dramatically.",
        [M("What matters more than reputation?", ["the course itself", "the campus", "the fees"], "the course itself"), M("What should you do before applying?", ["visit", "wait", "take a loan"], "visit"),
         TF("The writer says fees alone should decide.", "False"), M("When are you unlikely to regret your decision?", ["if you have done your research", "if the fees are low", "if you are young"], "if you have done your research"), G("Some students prefer a large university, ___ others thrive in a smaller one.", "whereas")]),
    "c1-cleft-sentences": ("What really matters",
        "It was in 2008 that Tsetsegee started her small bakery. What she wanted was a place where neighbours could meet, rather than just another shop. "
        "It is her bread that people talk about, but it is the atmosphere that keeps them coming back. 'What I enjoy most is seeing regular customers,' she says. "
        "The thing that surprised her was how quickly the bakery grew. All she had done was bake honest bread. 'It wasn't advertising that made us famous; it was word of mouth,' she explains. "
        "What worries her now is the rising price of flour, although it is the loyalty of her customers that gives her hope.",
        [M("When did Tsetsegee start the bakery?", ["in 2008", "in 2018", "in 1998"], "in 2008"), M("What made the bakery famous?", ["word of mouth", "advertising", "low prices"], "word of mouth"),
         TF("She wanted just another shop.", "False"), M("What worries her now?", ["the price of flour", "competition", "her health"], "the price of flour"), G("'What I enjoy most is seeing ___ customers,' she says.", "regular")]),
    "c1-advanced-relative-clauses": ("The old library",
        "The library, whose roof had been damaged by a storm, reopened last week. Its collection, much of which was donated by local families, includes books, some of which are over two hundred years old. "
        "The librarian, to whom I spoke on the opening day, explained that the building, in which generations of children have studied, will now include a café. "
        "'There were many people with whom we discussed the plan,' she said, 'most of whom supported it.' The architect, whose design won a national prize, wanted the place to feel welcoming. "
        "It is a space where people can read, which is exactly what its founders intended.",
        [M("What had damaged the library roof?", ["a storm", "a fire", "an earthquake"], "a storm"), M("What will the building now include?", ["a café", "a gym", "a cinema"], "a café"),
         TF("Most people opposed the plan.", "False"), M("Who won a national prize?", ["the architect", "the librarian", "the mayor"], "the architect"), G("The collection includes books, some of which are over two hundred years ___.", "old")]),
    "inversion-and-nominalisation": ("A rare discovery",
        "Not only did the team discover a previously unknown species of frog, but they also found its breeding ground. Rarely had scientists seen such a creature in the wild. "
        "Hardly had they published their results when other researchers called for a protection order. No sooner had the report appeared than the government promised to act. "
        "Under no circumstances should the area be opened to tourists, argued the lead researcher. The discovery of the species has led to an increase in public interest; "
        "its preservation is now a matter of national pride. Little did anyone expect that one small frog would unite so many people.",
        [M("What did the team discover?", ["a new species of frog", "a new river", "an ancient tool"], "a new species of frog"), M("What did the researchers want?", ["a protection order", "tourists", "more money"], "a protection order"),
         TF("The researchers want tourists to visit the area.", "False"), M("What has increased?", ["public interest", "temperature", "taxes"], "public interest"), G("Not only ___ the team discover a new frog, but they also found its breeding ground.", "did")]),
    "c1-concession-contrast": ("The price of fame",
        "Much as she loved performing, Aruna found the attention exhausting. Try as she might, she could never go shopping without being recognised. "
        "Admired though she was, she often felt lonely. Despite having millions of followers, she had few close friends. Whereas her fans saw a glamorous life, she saw a schedule with no room for spontaneity. "
        "Even so, she refused to complain. 'However hard it is, it's what I chose,' she said. "
        "Nevertheless, she announced a year-long break, saying that, much as she would miss the stage, she needed time to rediscover herself.",
        [M("What did Aruna find exhausting?", ["the attention", "the travel", "the rehearsals"], "the attention"), M("What does she plan to do?", ["take a year-long break", "retire for ever", "move abroad"], "take a year-long break"),
         TF("She complained constantly.", "False"), M("What did fans see?", ["a glamorous life", "a lonely person", "a sad person"], "a glamorous life"), G("Much as she loved performing, she found the attention ___.", "exhausting")]),
    "c1-hedging": ("An expert's cautious view",
        "'It would appear that the climate is changing faster than we thought,' says Dr Batbayar. 'There seems to be a link between rising temperatures and heavier rainfall, although it is difficult to be certain.' "
        "He is careful with his claims. 'This may suggest that coastal cities are at risk. It could be argued that the evidence is still limited, and further research is probably needed.' "
        "Critics say he is too cautious. 'In my view, a scientist should not overstate,' he replies. 'I tend to think that honesty about uncertainty builds trust, to some extent at least.'",
        [M("What does Dr Batbayar say about the climate?", ["It appears to change faster than thought.", "It is stable.", "It is cooling."], "It appears to change faster than thought."), M("Why is he careful with claims?", ["He thinks honesty builds trust.", "He is afraid.", "He is paid."], "He thinks honesty builds trust."),
         TF("He thinks the evidence is complete.", "False"), M("What do critics say?", ["He is too cautious.", "He is too bold.", "He is wrong."], "He is too cautious."), G("'This may ___ that coastal cities are at risk,' he says.", "suggest")]),
    "c1-participle-clauses": ("A long journey",
        "Having missed the last bus, Temuujin decided to walk. Walking along the empty road, he thought about his day. Exhausted by the long shift, he stopped to rest. "
        "Having been warned about wolves, he carried a torch. Sitting on a stone, he heard a noise. Frightened, he stood up, only to see a lost sheep, looking just as scared as he was. "
        "Laughing at himself, he led the sheep to a nearby farm. Given a bowl of hot soup by the farmer, he felt much better. "
        "Having thanked the family, he continued his journey, arriving home just before dawn.",
        [M("Why did Temuujin walk?", ["He missed the last bus.", "He liked walking.", "His car broke down."], "He missed the last bus."), M("What was making the noise?", ["a lost sheep", "a wolf", "a dog"], "a lost sheep"),
         TF("He arrived home before the evening.", "False"), M("What did the farmer give him?", ["hot soup", "a coat", "a bed"], "hot soup"), G("Having been warned about wolves, he carried a ___.", "torch")]),
    "c1-reporting-verbs": ("A press conference",
        "At the press conference, the minister claimed that the economy was recovering. She admitted that unemployment remained high, but insisted that the government had acted quickly. "
        "A journalist accused her of ignoring rural areas, which she strongly denied. She went on to assure reporters that funding would increase and urged citizens to remain patient. "
        "Opposition leaders have since dismissed the speech, arguing that it contained little new information. One commentator remarked that the minister's tone had been unusually defensive. "
        "The minister's office has refused to comment further.",
        [M("What did the minister claim?", ["The economy was recovering.", "Unemployment was low.", "Taxes would fall."], "The economy was recovering."), M("What did she admit?", ["Unemployment remained high.", "She had failed.", "Funding was cut."], "Unemployment remained high."),
         TF("She accepted the accusation about rural areas.", "False"), M("What did she urge citizens to do?", ["remain patient", "pay more", "move"], "remain patient"), G("The minister's office has ___ to comment further.", "refused")]),
    "c1-future-in-the-past": ("A turning point",
        "In 2015, Nomin was about to leave her village. She was going to study medicine in the capital, and she thought she would be back within a year. "
        "She had no idea that she would never return for good. She was to become a surgeon and, later, the head of a major hospital. Her mother had hoped she would take over the family shop, "
        "but she would later understand her daughter's choice. 'I was going to call every day,' Nomin remembers, 'but my schedule was never going to allow it.' "
        "The train was just leaving when she waved from the window, unaware of what lay ahead.",
        [M("Where was Nomin going to study?", ["in the capital", "abroad", "in her village"], "in the capital"), M("What did she become?", ["a surgeon", "a teacher", "a shopkeeper"], "a surgeon"),
         TF("She returned to the village for good.", "False"), M("What had her mother hoped?", ["that she would take over the shop", "that she would marry", "that she would stay"], "that she would take over the shop"), G("She was to ___ a surgeon.", "become")]),
    "c1-noun-clauses": ("The question of free time",
        "What people do with their free time reveals a great deal about them. Whether we realise it or not, how we spend our evenings shapes who we become. "
        "That many of us waste hours online is hardly surprising; why we do so is a more interesting question. Researchers have found that what we want to do and what we actually do are often different. "
        "The fact that people feel guilty suggests that they know the difference. It is worth considering whether a little planning could help. "
        "Whoever makes time for a hobby, however small, generally reports being happier.",
        [M("What does free time reveal?", ["a great deal about people", "nothing", "only age"], "a great deal about people"), M("What do researchers say about what we want and what we do?", ["They are often different.", "They are the same.", "They are unknown."], "They are often different."),
         TF("People who make time for a hobby are usually unhappier.", "False"), M("What might help?", ["a little planning", "more screens", "less sleep"], "a little planning"), G("The ___ that people feel guilty suggests that they know the difference.", "fact")]),
    "c1-subjunctive": ("A recommendation",
        "The committee recommended that the school be closed during the renovation. It is essential that every parent be informed in advance, and the headteacher insisted that all pupils attend temporary classes elsewhere. "
        "'I suggest that he take a week to consider the proposal,' said one member. Another demanded that the report be published. If it were up to me, I would postpone the work, "
        "but it is vital that the building be made safe. Were the council to refuse, the project would collapse. The mayor requested that the decision not be delayed any longer.",
        [M("What did the committee recommend?", ["that the school be closed", "that it stay open", "that it be sold"], "that the school be closed"), M("Who must be informed?", ["every parent", "only teachers", "the mayor"], "every parent"),
         TF("The mayor wanted the decision delayed.", "False"), M("What would happen if the council refused?", ["The project would collapse.", "The school would open.", "Nothing."], "The project would collapse."), G("It is vital that the building ___ made safe.", "be")]),
    "c1-verb-object-patterns": ("Learning to lead",
        "My manager made me realise that leading a team is about trust. She let us choose our own deadlines and encouraged us to speak openly. When I made a mistake, she didn't blame me; she helped me understand why it had happened. "
        "She advised me to listen more and persuaded the board to give our team more freedom. 'I don't want you to depend on me,' she told us. She taught me to ask questions, and she warned me not to rely on assumptions. "
        "I remember her watching us work and saying, 'I'd like to see you take the lead.' Now, when I manage others, I try to let them grow.",
        [M("What is leading a team about?", ["trust", "rules", "money"], "trust"), M("What did the manager let the team choose?", ["their own deadlines", "their salaries", "their managers"], "their own deadlines"),
         TF("She blamed the writer for mistakes.", "False"), M("What did she persuade the board to do?", ["give the team more freedom", "fire someone", "buy new desks"], "give the team more freedom"), G("She warned me not to ___ on assumptions.", "rely")]),
    "c1-permission-obligation": ("A new employee's guide",
        "New staff needn't wear a suit, but they are expected to dress smartly. You are allowed to work from home on Fridays, provided that you inform your manager. "
        "Employees are required to complete safety training within a month, and it is compulsory to attend the annual meeting. You aren't permitted to share confidential information. "
        "You may take a break whenever you wish, as long as the work is done. Staff are not obliged to work overtime, although many choose to. "
        "Under no circumstances should passwords be shared. If in doubt, you ought to ask a colleague.",
        [M("What are staff expected to do about dress?", ["dress smartly", "wear a uniform", "dress casually"], "dress smartly"), M("When can you work from home?", ["on Fridays", "every day", "never"], "on Fridays"),
         TF("Overtime is compulsory.", "False"), M("What must staff complete within a month?", ["safety training", "a report", "a course"], "safety training"), G("You aren't ___ to share confidential information.", "permitted")]),
    "c1-past-modals-criticism": ("A missed chance",
        "The match should have been easy to win. The team ought to have scored in the first half, and the captain could have passed instead of shooting. "
        "'We needn't have panicked,' said the coach afterwards. 'We should have kept calm.' Fans were less polite. 'He shouldn't have changed the goalkeeper,' said one, 'and they might at least have tried a different strategy.' "
        "The goalkeeper, who had been substituted, said that he couldn't have done more. In hindsight, the coach admitted that he must have made the wrong decision. "
        "'We'll learn from it,' he promised. 'We needn't be too hard on ourselves.'",
        [M("What should the team have done in the first half?", ["scored", "rested", "changed players"], "scored"), M("What did the coach say?", ["We should have kept calm.", "We played perfectly.", "The referee was wrong."], "We should have kept calm."),
         TF("The goalkeeper said he could have done more.", "False"), M("What do fans criticise?", ["changing the goalkeeper", "the stadium", "the ticket price"], "changing the goalkeeper"), G("'We ___ have panicked,' said the coach.", "needn't")]),
    "c1-formal-future": ("An announcement",
        "The company is to open a new branch in Darkhan next spring. The director is due to attend the opening ceremony, which is expected to take place in April. "
        "Some 200 jobs are set to be created, and local suppliers are likely to benefit. The branch will be fitted with solar panels, in line with the firm's commitment to sustainability. "
        "Candidates are asked to submit applications by the end of March; interviews will be conducted in early April. The project is bound to attract attention, and the mayor is about to make a statement. "
        "The company is to publish further details shortly.",
        [M("Where will the new branch be?", ["in Darkhan", "in Erdenet", "in Choibalsan"], "in Darkhan"), M("How many jobs will be created?", ["about 200", "about 20", "about 2,000"], "about 200"),
         TF("Interviews will be held in early April.", "True"), M("What will the branch have?", ["solar panels", "a gym", "a theatre"], "solar panels"), G("Candidates are asked to submit applications by the end of ___.", "March")]),
    "c1-compound-possessive-nouns": ("My grandmother's village",
        "My grandmother's village lies two hours from the capital by car. It is the kind of place where a farmer's day begins before the sun. "
        "There is a children's playground next to the old schoolhouse, and a boys' football team trains there on Saturdays. In the centre stands the village leader's house, a two-storey building with a tiled roof. "
        "A twenty-minute walk away is a ten-hectare field, where a sheep farmer's family has lived for generations. "
        "At my grandmother's table, a three-course meal is never unusual. She has a friend's recipe for dumplings and my cousins' favourite cake. It is a place I would never swap for a city flat.",
        [M("How far is the village from the capital?", ["two hours by car", "ten minutes", "a day"], "two hours by car"), M("Who trains on Saturdays?", ["a boys' football team", "a women's choir", "the farmers"], "a boys' football team"),
         TF("The village leader's house has one storey.", "False"), M("What is never unusual at the grandmother's table?", ["a three-course meal", "fast food", "silence"], "a three-course meal"), G("A twenty-minute ___ away is a ten-hectare field.", "walk")]),
    "c1-ellipsis-substitution": ("Choosing a gift",
        "'Which one do you prefer?' Tuya asked, pointing at two scarves. 'The blue one,' I said. 'I'd like to buy one too, but I can't afford to.' "
        "'Neither can I,' she replied. 'Shall we ask Bat? He might know.' 'I think so.' We walked to the shop, where Bat was repairing a clock. "
        "'Do you know a good place for presents?' 'I do. There is one near the station, if you don't mind walking.' 'I don't.' "
        "He smiled. 'And so do I, actually; I'll join you after lunch.' We bought a scarf and a book, and Tuya wrapped both. 'I wanted to,' she said, 'and now I have.'",
        [M("Which scarf does the writer prefer?", ["the blue one", "the red one", "the green one"], "the blue one"), M("Where is Bat?", ["in a shop repairing a clock", "at the station", "at home"], "in a shop repairing a clock"),
         TF("There is a good place for presents near the station.", "True"), M("What did they buy?", ["a scarf and a book", "a clock", "a bag"], "a scarf and a book"), G("'Neither can I,' she ___.", "replied")]),
}
