"""C1 listening lessons, one per grammar unit (own content, English only). Longer and denser than B2: several speakers,
indirect answers, figures that change, and opinions that are qualified rather than stated."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

LISTEN = {
    "c1-have-get": ("Renovating the house",
        "Architect: So, Mrs Daniels, what work do you plan to have done first? Mrs Daniels: We're having the roof replaced next month, and we've had the electrics checked already. "
        "Architect: Did you get the quote in writing? Mrs Daniels: Yes, though my husband got the builders to lower it by almost a thousand pounds. Architect: Impressive. And the windows? "
        "Mrs Daniels: We'd like to get them double-glazed, but we can't have anything done until the planning office has approved it. Architect: Then I'd get the application sent this week. "
        "Mrs Daniels: We'll get our neighbour to sign the form too, since she had the same work done last year and had no problems. Architect: In that case you should have it all finished by October.",
        [M("What is being done next month?", ["The roof is being replaced.", "The windows are being fitted.", "The electrics are being checked."], "The roof is being replaced."),
         M("How did Mr Daniels save money?", ["He persuaded the builders to lower the price.", "He did the work himself.", "He changed the plans."], "He persuaded the builders to lower the price."),
         M("What are they waiting for before fitting the windows?", ["planning approval", "a loan", "good weather"], "planning approval"),
         TF("The neighbour had a problem with similar work.", "False"), G("The work should be finished by ___.", ["October", "october"])]),
    "c1-discourse-markers": ("Seminar introduction",
        "Lecturer: To begin with, let me outline today's topic. Firstly, we will look at the causes of inflation. Secondly, we'll consider its effects. That said, I don't want to oversimplify. "
        "On the one hand, moderate inflation can encourage spending; on the other hand, it hurts people on fixed incomes. As a result, governments face a difficult balance. "
        "Incidentally, you'll find the reading list online. Having said that, I'd encourage you to challenge every claim today, since a seminar works best when it is a genuine discussion rather than a lecture in disguise. "
        "Student: Could we also look at deflation? Lecturer: In due course, yes, but let's not get ahead of ourselves. To sum up, we will move from causes to effects to policy.",
        [M("What will the seminar look at first?", ["the causes of inflation", "the effects of inflation", "government policy"], "the causes of inflation"),
         M("Who is hurt by moderate inflation?", ["people on fixed incomes", "all governments", "young students"], "people on fixed incomes"),
         M("What does the lecturer want students to do?", ["challenge every claim", "take notes silently", "read in advance"], "challenge every claim"),
         TF("The lecturer agrees to discuss deflation immediately.", "False"), G("The reading list is ___.", "online")]),
    "c1-habits-would-will": ("Memories of a grandfather",
        "Interviewer: Tell me about your grandfather, Ms Kerr. Ms Kerr: He would get up at five every morning, light the stove and make tea for the whole house. He'd sit by the window for an hour, and he'd never say a word until the tea was finished. "
        "Interviewer: Did he have any irritating habits? Ms Kerr: He would hum constantly, and he was always losing his glasses. Even now, I will leave my keys in odd places, which my mother says I get from him. "
        "Interviewer: What else do you remember? Ms Kerr: On Sundays he used to take us to the river. He would tell stories about fishing trips that probably never happened, and we'd listen for hours. "
        "Interviewer: It sounds idyllic. Ms Kerr: It was, though he could be stubborn. He'd refuse to wear a coat even in winter.",
        [M("What would the grandfather do first thing in the morning?", ["make tea for everyone", "go fishing", "read the paper"], "make tea for everyone"),
         M("Which habit has Ms Kerr inherited?", ["leaving her keys in odd places", "humming", "getting up at five"], "leaving her keys in odd places"),
         M("What does she say about his fishing stories?", ["They probably never happened.", "They were all true.", "They were boring."], "They probably never happened."),
         TF("He always wore a coat in winter.", "False"), G("On Sundays he used to take them to the ___.", "river")]),
    "c1-pronouns-conjunctions": ("Choosing a university",
        "Student: Dr Ahmed, I can't decide between Leeds and Bristol. Neither seems perfect, yet both have strengths. Dr Ahmed: Whichever you choose, you'll need good grades, whereas some places care more about interviews. "
        "Student: My sister went to Leeds, and she enjoyed it, although she says the winters are hard. Dr Ahmed: Provided that you're happy to cook for yourself, Bristol's flats are cheaper, unless you want to live in halls. "
        "Student: Either way I'd need a part-time job. Dr Ahmed: Each of them offers one, as long as you apply early. Student: So whichever I pick, I should apply by January? Dr Ahmed: Precisely, otherwise the best positions will go.",
        [M("What does the student's sister say about Leeds?", ["The winters are hard.", "The flats are cheap.", "The course is easy."], "The winters are hard."),
         M("When are Bristol's flats cheaper?", ["if you cook for yourself", "if you live in halls", "if you apply late"], "if you cook for yourself"),
         M("When should the student apply?", ["by January", "by March", "after the interview"], "by January"),
         TF("Dr Ahmed says grades don't matter.", "False"), G("The student will need a part-time ___.", "job")]),
    "c1-cleft-sentences": ("What really matters",
        "Interviewer: What made you change careers? Woman: What I wanted was more freedom. It wasn't the money that attracted me; it was the chance to work outdoors. Interviewer: Was there a turning point? "
        "Woman: Yes. What happened was that my company moved to another city. It was then that I realised how unhappy I was. Interviewer: And what do you miss? Woman: The one thing I miss is my old team. "
        "All I need now is a few more customers. Interviewer: Would you ever go back? Woman: What I'd do differently is keep in touch with the old team. It's not that I regret leaving; it's that I underestimated how much I'd miss the daily conversations.",
        [M("What did the woman want most?", ["more freedom", "more money", "a bigger team"], "more freedom"),
         M("What was the turning point?", ["Her company moved to another city.", "She lost her job.", "She won a prize."], "Her company moved to another city."),
         M("What does she say she would do differently?", ["keep in touch with her old team", "stay in the company", "choose another city"], "keep in touch with her old team"),
         TF("Money was the main reason she changed careers.", "False"), G("All she needs now is a few more ___.", "customers")]),
    "c1-advanced-relative-clauses": ("A village history",
        "Guide: The church, whose tower you can see from here, was built by a man who had made his fortune abroad. Visitor: Was he the person after whom the square is named? Guide: Not exactly. "
        "The square, which is named after his daughter, is where the market, held every Thursday, has always taken place. Visitor: And the house on the corner? Guide: That is the house in which the poet lived, a poet whose work, much of it written here, is now studied in schools. "
        "Visitor: Can we go inside? Guide: Only the garden, the gate of which is open until five. The rooms, most of which are fragile, are closed to the public.",
        [M("Who built the church?", ["a man who had made a fortune abroad", "the poet", "the daughter"], "a man who had made a fortune abroad"),
         M("After whom is the square named?", ["the builder's daughter", "the poet", "the builder"], "the builder's daughter"),
         M("What can visitors enter?", ["the garden", "the rooms", "the church tower"], "the garden"),
         TF("The market is held every Friday.", "False"), G("The garden gate is open until ___.", ["five", "5"])]),
    "inversion-and-nominalisation": ("Seminar: renewable energy",
        "Professor: Never before has so much investment gone into renewable energy. Not only are costs falling, but efficiency is rising as well. Student: Is there any downside? "
        "Professor: Rarely do experts disagree about the benefits, but seldom do they agree on the speed of change. Under no circumstances should we assume that the transition will be quick. "
        "The decline in the price of solar panels, the expansion of wind farms and the improvement in battery storage have all contributed to growth. Student: What about nuclear? "
        "Professor: Little did planners expect that public attitudes would shift so quickly. Only when storage becomes cheap will renewables fully replace fossil fuels.",
        [M("What is said about investment in renewables?", ["It has never been higher.", "It is falling.", "It is stable."], "It has never been higher."),
         M("What do experts rarely agree on?", ["the speed of change", "the benefits", "the price of panels"], "the speed of change"),
         M("When will renewables fully replace fossil fuels?", ["when storage becomes cheap", "next year", "when nuclear closes"], "when storage becomes cheap"),
         TF("The professor expects the transition to be quick.", "False"), G("Costs are falling and ___ is rising.", ["efficiency", "Efficiency"])]),
    "c1-concession-contrast": ("A mixed review",
        "Critic: Admittedly, the film looks beautiful. Nevertheless, the story is thin. Host: Granted, but surely the acting makes up for it? Critic: To some extent, yes. Even so, two hours is too long, however good the actors are. "
        "Host: Whereas the novel took time over each character, the film rushes. Critic: Precisely. Still, I would recommend it, if only for the music. Host: And the ending? "
        "Critic: Frankly, it was predictable. That said, one scene near the end is so moving that I forgave most of the faults. Host: So, a qualified recommendation. Critic: Exactly.",
        [M("What is the critic's main complaint?", ["the thin story", "the music", "the acting"], "the thin story"),
         M("Why does the critic still recommend the film?", ["for the music", "for the ending", "for the length"], "for the music"),
         M("What does the critic say about the ending?", ["It was predictable.", "It was surprising.", "It was confusing."], "It was predictable."),
         TF("The critic does not recommend the film at all.", "False"), G("The critic gives a qualified ___.", "recommendation")]),
    "c1-hedging": ("Presenting the findings",
        "Professor: So, what did your survey show? Student: It would appear that students who sleep more tend to score higher, although the results are not entirely conclusive. Professor: Can we say that sleep improves grades? "
        "Student: Not necessarily. There seems to be a link, but it may well be that motivated students simply look after themselves better. Professor: Quite. How many people took part? Student: Roughly two hundred, so the sample is relatively small. "
        "I should add that the questionnaire relied on self-reporting, which may have led some participants to overestimate their sleep. Professor: That is worth acknowledging in your conclusion. I'd suggest you present it as an indication rather than proof.",
        [M("What does the student claim?", ["There seems to be a link between sleep and grades.", "Sleep proves higher grades.", "Grades cause better sleep."], "There seems to be a link between sleep and grades."),
         M("Why can't they say sleep improves grades?", ["Motivated students may look after themselves better.", "The survey was too long.", "Nobody slept enough."], "Motivated students may look after themselves better."),
         M("What weakness does the student mention?", ["self-reported data", "too many questions", "a biased professor"], "self-reported data"),
         TF("The sample is described as very large.", "False"), G("The professor suggests presenting it as an ___ rather than proof.", "indication")]),
    "c1-participle-clauses": ("A travel story",
        "Speaker: Having missed the last bus, we decided to walk. Walking along the empty road, we noticed a light in the distance. Exhausted and hungry, we knocked on the door. "
        "The farmer, woken by the noise, came out holding a lamp. Having listened to our story, he invited us in. Seated by the fire, we drank hot tea. Warmed and rested, we thanked him and left at dawn. "
        "Looking back, it was the kindest welcome I have ever received. Having promised to return, I went back the following spring, bringing a gift for the family.",
        [M("Why did they walk?", ["They had missed the last bus.", "They loved walking.", "Their car broke down."], "They had missed the last bus."),
         M("What did the farmer do after hearing their story?", ["invited them in", "called the police", "sent them away"], "invited them in"),
         M("When did the speaker go back?", ["the following spring", "the next day", "the next winter"], "the following spring"),
         TF("They left the farm at midnight.", "False"), G("They drank hot ___ by the fire.", "tea")]),
    "c1-reporting-verbs": ("Press conference",
        "Reporter: The minister admitted that mistakes had been made. She denied having ignored the warnings, and she insisted on publishing the full report. Spokesman: The opposition accused the government of hiding facts, and they demanded that an inquiry be held. "
        "The minister promised to cooperate, but she warned them not to expect quick results. Reporter: Experts have suggested that reforms may take years. Spokesman: The prime minister is said to have urged all departments to publish their data, "
        "and a senior official has since denied that any information was withheld. Reporter: Critics, however, claim that key documents were delayed.",
        [M("What did the minister admit?", ["Mistakes had been made.", "She ignored warnings.", "She would resign."], "Mistakes had been made."),
         M("What did the opposition demand?", ["an inquiry", "an election", "her resignation"], "an inquiry"),
         M("What did the senior official deny?", ["that information was withheld", "that reforms are needed", "that an inquiry is needed"], "that information was withheld"),
         TF("The minister agreed that she had ignored the warnings.", "False"), G("Experts have suggested that reforms may take ___.", "years")]),
    "c1-future-in-the-past": ("The conference that changed",
        "Organiser: When we planned the conference, we were going to hold it in the main hall, but it was about to be repainted. Delegate: So where did it end up? Organiser: We were to use the hotel ballroom, "
        "but then the hotel was due to close for renovation. In the end we moved online. Delegate: I thought the keynote speaker was going to travel from Canada. Organiser: She was supposed to, but her flight was cancelled, "
        "and she was to arrive on Tuesday at the latest. Instead she spoke by video, which turned out well. Delegate: Did you think so many people would log in? Organiser: We thought about two hundred would, but nearly nine hundred did.",
        [M("Why couldn't they use the main hall?", ["It was about to be repainted.", "It was too small.", "It was booked."], "It was about to be repainted."),
         M("Why did the conference go online?", ["The hotel was due to close for renovation.", "Nobody could travel.", "The speaker refused."], "The hotel was due to close for renovation."),
         M("How many people logged in?", ["nearly nine hundred", "about two hundred", "about five hundred"], "nearly nine hundred"),
         TF("The speaker travelled from Canada.", "False"), G("The keynote was given by ___.", "video")]),
    "c1-noun-clauses": ("A difficult decision",
        "Sister: What worries me is that you haven't told Mum yet. Brother: The fact that I'm moving abroad isn't something I can say lightly. Sister: Whether she'll understand depends on how you explain it. "
        "Brother: I know. What I can't decide is whether to tell her before or after I've signed the contract. Sister: That you're nervous is natural, but you can't hide it forever. Brother: I'm afraid that she'll feel I'm abandoning her. "
        "Sister: Why don't you let her decide how she feels? Brother: You're right. I'll tell her on Sunday, which is when she's usually in the best mood.",
        [M("What worries the sister?", ["He hasn't told their mother yet.", "He is too young.", "He has no money."], "He hasn't told their mother yet."),
         M("What can't the brother decide?", ["whether to tell her before or after signing", "which country to choose", "who to tell first"], "whether to tell her before or after signing"),
         M("When will he tell her?", ["on Sunday", "on Friday", "next month"], "on Sunday"),
         TF("The brother is not nervous.", "False"), G("He is afraid she'll feel he is ___ her.", ["abandoning", "leaving"])]),
    "c1-subjunctive": ("Committee rules",
        "Chair: It is essential that every member be present on Monday. I suggest that the vote be postponed until the report is ready. Member: I insist that all documents be sent in advance. "
        "Chair: It is vital that nobody speak to the press before the decision. Member: If I were you, I'd propose that the meeting be held online. Chair: I recommend that we take that option, provided that it be recorded. "
        "Furthermore, I would ask that any objections be raised before the end of the week, and that the minutes be circulated as soon as possible. Member: I move that we adopt these rules. Chair: Seconded.",
        [M("When must every member be present?", ["on Monday", "on Friday", "next month"], "on Monday"),
         M("What does the chair suggest postponing?", ["the vote", "the report", "the meeting"], "the vote"),
         M("What must nobody do before the decision?", ["speak to the press", "send documents", "vote"], "speak to the press"),
         TF("The member wants documents sent after the meeting.", "False"), G("The chair recommends that the meeting be ___.", ["recorded", "held online"])]),
    "c1-verb-object-patterns": ("Parents and teenagers",
        "Presenter: Today's topic is how parents handle teenagers. Psychologist: Many parents let their children make mistakes, which I think is healthy. Others forbid them to go out, or force them to study every evening, "
        "which tends to backfire. Presenter: What should parents do? Psychologist: Encourage them to take responsibility. Persuade, don't order. I'd advise parents to listen before they warn their teenagers about risks. "
        "Presenter: Have you ever made your own children do something they hated? Psychologist: Frequently! I made them practise the violin, and I regret it. One of them still can't bear to see one. Presenter: A cautionary tale.",
        [M("What does the psychologist say about letting children make mistakes?", ["It is healthy.", "It is dangerous.", "It is lazy."], "It is healthy."),
         M("What happens when parents force teenagers to study every evening?", ["It tends to backfire.", "Grades improve.", "They study less."], "It tends to backfire."),
         M("What did the psychologist make the children do?", ["practise the violin", "study maths", "cook dinner"], "practise the violin"),
         TF("The psychologist advises parents to order teenagers.", "False"), G("The psychologist says: persuade, don't ___.", "order")]),
    "c1-permission-obligation": ("Starting at the company",
        "HR officer: Welcome aboard. First, you're required to sign the confidentiality agreement. New employee: Is it compulsory to wear a uniform? HR officer: Not at all, but you're expected to dress smartly. "
        "You're allowed to work from home on Wednesdays, provided your manager approves. New employee: Am I supposed to log my hours? HR officer: Yes, and you needn't do it daily, but weekly records are obligatory. "
        "You're not permitted to install your own software, and visitors mustn't enter the lab unaccompanied. New employee: What about annual leave? HR officer: You're entitled to twenty-five days, though you're encouraged to take them in blocks.",
        [M("What must the new employee sign first?", ["a confidentiality agreement", "a uniform order", "a holiday form"], "a confidentiality agreement"),
         M("When can employees work from home?", ["on Wednesdays, with approval", "every day", "never"], "on Wednesdays, with approval"),
         M("How many days of leave is the employee entitled to?", ["twenty-five", "twenty", "thirty"], "twenty-five"),
         TF("Wearing a uniform is compulsory.", "False"), G("Visitors mustn't enter the lab ___.", "unaccompanied")]),
    "c1-past-modals-criticism": ("After the failure",
        "Manager: The launch was a disaster. We should have tested the app first. Developer: We could have asked more users, and we ought to have listened to the feedback. Manager: You needn't have rushed the release. "
        "Developer: I know. If we had waited, we might have avoided the crash. Manager: Still, you shouldn't blame yourself. We needn't have panicked either. Developer: Next time, we ought to have a small group of testers from the start. "
        "Manager: Agreed. I'd also suggest that you shouldn't have to work weekends to fix mistakes that could have been prevented. Let's learn from it.",
        [M("What should they have done before the launch?", ["tested the app", "hired more staff", "lowered the price"], "tested the app"),
         M("What might waiting have prevented?", ["the crash", "the cost", "the feedback"], "the crash"),
         M("What does the manager think about weekend work?", ["It shouldn't be needed to fix preventable mistakes.", "It is normal.", "It is required."], "It shouldn't be needed to fix preventable mistakes."),
         TF("The manager wants the developer to take all the blame.", "False"), G("They should ___ from it.", "learn")]),
    "c1-formal-future": ("The new terminal",
        "Presenter: Next on the programme, the airport authority announced that the new terminal is to open in March. Official: The first flights are due to depart at six in the morning, "
        "and the minister is expected to cut the ribbon. Presenter: Will passengers be affected? Official: Passengers are about to see shorter queues. We are on the point of installing automatic gates, "
        "which will be in operation by the summer. Presenter: What happens to the old terminal? Official: It will be demolished, and a park is set to replace it. Presenter: When? Official: Work is scheduled to begin next year.",
        [M("When is the new terminal to open?", ["in March", "in June", "next year"], "in March"),
         M("When are the first flights due to leave?", ["at six in the morning", "at noon", "at midnight"], "at six in the morning"),
         M("What will replace the old terminal?", ["a park", "a hotel", "a car park"], "a park"),
         TF("The automatic gates are already in operation.", "False"), G("Work on the old terminal is scheduled to begin next ___.", "year")]),
    "c1-compound-possessive-nouns": ("An office move",
        "Manager: Let's go through the move, team. The company's new offices are on the third floor of the old bank building. Assistant: Which department's desks go first? Manager: The accountants'. "
        "The sales team's laptops will follow on Wednesday. Assistant: What about the managing director's office? Manager: Her secretary's desk is already there, but the director's chair arrives next week. "
        "Assistant: Is there a coffee area? Manager: Yes, a staff room, a meeting room and a visitors' car park. The cleaners' cupboard is near the lift, and the janitor's keys are at reception.",
        [M("Which desks are moved first?", ["the accountants'", "the sales team's", "the director's"], "the accountants'"),
         M("When do the sales team's laptops arrive?", ["on Wednesday", "on Monday", "next week"], "on Wednesday"),
         M("Where are the janitor's keys?", ["at reception", "in the lift", "in the staff room"], "at reception"),
         TF("The director's chair is already there.", "False"), G("The new offices are on the ___ floor.", "third")]),
    "c1-ellipsis-substitution": ("A restaurant booking",
        "Caller: Good evening. I'd like to book a table for six, please. Staff: Certainly. For what time? Caller: Eight, if possible. Staff: I'm afraid we're full at that time, but we could offer you half past. "
        "Caller: I'd rather have a table by the window, if that's possible. Staff: It is, though the ones inside are quieter. Caller: Then we'll take one of those. Staff: May I take a name? Caller: Fraser. And could we have a high chair? "
        "Staff: Of course. Do you need one or two? Caller: Just one. Staff: Wonderful. Is there anything else I can do? Caller: Yes, but not now. I'll call back if I think of it.",
        [M("What time does the caller get?", ["half past eight", "eight", "nine"], "half past eight"),
         M("What kind of table do they take?", ["an inside table", "a table by the window", "an outdoor table"], "an inside table"),
         M("How many high chairs?", ["one", "two", "none"], "one"),
         TF("The restaurant has a table free at eight.", "False"), G("The booking is under the name ___.", "Fraser")]),
}
