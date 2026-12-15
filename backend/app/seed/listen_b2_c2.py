"""Extra listening lessons for B2, C1 and C2 units (own content, English only). slug -> (title, script, questions)."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

LISTEN = {
    # ---------------- B2 ----------------
    "b2-third-conditional": ("The missed opportunity",
        "Helen: Did you hear about Mark's job interview? Peter: Yes. If he had left home ten minutes earlier, he wouldn't have missed the train. "
        "Helen: And if he had phoned the company, they might have waited for him. Peter: Exactly. But his phone had run out of battery. "
        "Helen: If I had been in his position, I would have taken a taxi. Peter: A taxi would have cost a fortune, and it wouldn't have arrived in time anyway because of the roadworks. "
        "Helen: So what happens now? Peter: They've promised him a second interview next week.",
        [M("Why did Mark miss the train?", ["He left home too late.", "The train was cancelled.", "He lost his ticket."], "He left home too late."),
         M("Why didn't Mark phone the company?", ["His battery had run out.", "He forgot the number.", "He was too embarrassed."], "His battery had run out."),
         M("According to the second speaker, a taxi would have", ["been stuck in roadworks", "saved time", "been cheap"], "been stuck in roadworks"),
         TF("Mark has lost the chance of the job completely.", "False"), G("Mark will have a second interview next ___.", "week")]),
    "b2-wish-if-only": ("Regrets and wishes",
        "Interviewer: You are famous now, but do you ever have regrets? Singer: Of course. I wish I had finished university. My parents begged me to stay, and I wish I had listened. "
        "Interviewer: And what about your life today? Singer: I wish I had more free time. If only I could spend a whole weekend at home. "
        "Interviewer: Do you wish you lived in a quieter place? Singer: Not really. I wish people would stop following me, but I love the city.",
        [M("What does the singer regret?", ["not finishing university", "leaving the city", "choosing music"], "not finishing university"),
         M("What does the singer wish for now?", ["more free time", "a bigger house", "a quieter job"], "more free time"),
         M("What does the singer want people to stop doing?", ["following them", "writing about them", "phoning them"], "following them"),
         TF("The singer would like to move to a quieter place.", "False"), G("The singer's parents ___ them to stay at university.", ["begged", "asked", "urged"])]),
    "b2-reported-questions": ("A police statement",
        "Officer: Mrs Rose, I'll tell my colleague what the witness said. She asked me whether the case was serious. Then she wanted to know if she had to go to court. "
        "I explained that she might be called later. She also asked how long the investigation would take. I told her that I didn't know. "
        "Finally she asked where she could find the report, and I said it would be online by Friday.",
        [M("What did the witness want to know first?", ["whether the case was serious", "how long it would take", "where to find the report"], "whether the case was serious"),
         M("What did the officer say about court?", ["She might be called later.", "She must go tomorrow.", "She would never go."], "She might be called later."),
         M("When will the report be online?", ["by Friday", "by Monday", "next month"], "by Friday"),
         TF("The officer knew how long the investigation would take.", "False"), G("The witness asked ___ she could find the report.", "where")]),
    "b2-future-perfect": ("Goals for the year",
        "Adviser: By this time next year, what will you have achieved, Daniel? Daniel: I will have finished my degree, and I'll have saved enough money to travel. "
        "Adviser: And by the age of thirty? Daniel: By then, I will have been working for five years, and I hope I'll have bought a small flat. "
        "Adviser: Will you have started a family? Daniel: Probably not. By thirty I won't have had time for that.",
        [M("What will Daniel have done by next year?", ["finished his degree", "bought a flat", "started a family"], "finished his degree"),
         M("What does he hope to have bought by thirty?", ["a small flat", "a car", "a business"], "a small flat"),
         M("How long will he have been working by thirty?", ["five years", "ten years", "two years"], "five years"),
         TF("Daniel expects to have a family by thirty.", "False"), G("Daniel will have saved enough money to ___.", "travel")]),
    "b2-have-something-done": ("At the garage",
        "Mechanic: Good morning. How can I help? Customer: I need to have my car serviced, and I'd like to have the brakes checked as well. "
        "Mechanic: Certainly. Have you had the oil changed recently? Customer: No. I had the tyres replaced in March, but not the oil. "
        "Mechanic: We can do everything today. You'll have it done by five. Customer: Perfect. I'm also having my windows tinted next week, so I'd like a price for that.",
        [M("What does the customer want to have checked?", ["the brakes", "the lights", "the windows"], "the brakes"),
         M("What did the customer have replaced in March?", ["the tyres", "the oil", "the brakes"], "the tyres"),
         M("When will the work be done?", ["by five", "tomorrow", "next week"], "by five"),
         TF("The customer has already had the oil changed.", "False"), G("The customer is having the windows ___ next week.", "tinted")]),
    "b2-past-modals-deduction": ("Who took the laptop?",
        "Manager: Someone has taken the laptop from the meeting room. Assistant: It can't have been Tom. He was on holiday all week. "
        "Manager: It might have been the cleaner. Assistant: She must have seen it, but she wouldn't have taken it. She's very honest. "
        "Manager: Then it could have been a visitor. Assistant: Yes, the visitors' list shows that a technician came yesterday. He may have borrowed it for repairs. "
        "Manager: He should have asked first!",
        [M("Why can't it have been Tom?", ["He was on holiday.", "He was ill.", "He was in a meeting."], "He was on holiday."),
         M("What does the assistant think about the cleaner?", ["She wouldn't have taken it.", "She must have taken it.", "She was away."], "She wouldn't have taken it."),
         M("Who may have borrowed the laptop?", ["a technician", "a student", "the manager"], "a technician"),
         TF("The manager is sure who took the laptop.", "False"), G("The technician should have ___ first.", "asked")]),
    "b2-contrast-purpose": ("Planning the campaign",
        "Director: Although sales were good last year, we still need a new campaign. Designer: Despite the high sales, our social media numbers are falling. "
        "Director: We'll hire an influencer in order to reach younger customers. Designer: Even though it's expensive, it's worth trying. "
        "Director: We'll film the advert in the city so that people recognise the places. Designer: However, we must keep the budget low. Whereas last year we spent a lot on printing, this year it will all be online.",
        [M("Why will they hire an influencer?", ["to reach younger customers", "to cut costs", "to print leaflets"], "to reach younger customers"),
         M("What is falling?", ["social media numbers", "sales", "the budget"], "social media numbers"),
         M("Where will they film the advert?", ["in the city", "in a studio", "abroad"], "in the city"),
         TF("This year most of the campaign will be printed.", "False"), G("The designer says they must keep the ___ low.", "budget")]),
    "b2-passive-advanced": ("A news report",
        "Presenter: Good evening. A new museum is believed to have been built in the north of the city. Reporter: Yes. The museum is said to be the largest in the country, "
        "and it is expected to attract a million visitors a year. Presenter: Who was it designed by? Reporter: It was designed by a young architect who is thought to be only thirty. "
        "The opening ceremony is being prepared at the moment, and the president is going to be invited. Presenter: Has the date been fixed? Reporter: It hasn't been announced yet.",
        [M("How many visitors are expected each year?", ["a million", "a hundred thousand", "ten thousand"], "a million"),
         M("Who designed the museum?", ["a young architect", "a famous artist", "the president"], "a young architect"),
         M("What is being prepared at the moment?", ["the opening ceremony", "the exhibition", "the car park"], "the opening ceremony"),
         TF("The opening date has been announced.", "False"), G("The museum is said to be the ___ in the country.", "largest")]),
    # ---------------- C1 ----------------
    "c1-hedging": ("Presenting the findings",
        "Professor: So, what did your survey show? Student: It would appear that students who sleep more tend to score higher, although the results are not entirely conclusive. "
        "Professor: Can we say that sleep improves grades? Student: Not necessarily. There seems to be a link, but it may well be that motivated students simply look after themselves better. "
        "Professor: Quite. How many people took part? Student: Roughly two hundred, so the sample is relatively small. Professor: Then I'd suggest you present it as an indication rather than proof.",
        [M("What does the student claim?", ["There seems to be a link between sleep and grades.", "Sleep proves higher grades.", "Grades cause better sleep."], "There seems to be a link between sleep and grades."),
         M("Why can't they say sleep improves grades?", ["Motivated students may look after themselves better.", "The survey was too long.", "Nobody slept enough."], "Motivated students may look after themselves better."),
         M("What does the professor recommend?", ["presenting it as an indication", "repeating the survey", "dropping the project"], "presenting it as an indication"),
         TF("The sample is described as very large.", "False"), G("Roughly two ___ people took part.", "hundred")]),
    "c1-discourse-markers": ("Seminar introduction",
        "Lecturer: To begin with, let me outline today's topic. Firstly, we will look at the causes of inflation. Secondly, we'll consider its effects. "
        "That said, I don't want to oversimplify. On the one hand, moderate inflation can encourage spending; on the other hand, it hurts people on fixed incomes. "
        "As a result, governments face a difficult balance. Incidentally, you'll find the reading list online. To sum up, we will move from causes to effects to policy.",
        [M("What will the lecture look at first?", ["the causes of inflation", "the effects of inflation", "government policy"], "the causes of inflation"),
         M("Who is hurt by inflation?", ["people on fixed incomes", "all governments", "young students"], "people on fixed incomes"),
         M("Where is the reading list?", ["online", "in the library", "in the handout"], "online"),
         TF("The lecturer says inflation always discourages spending.", "False"), G("Governments face a difficult ___.", "balance")]),
    "c1-cleft-sentences": ("What really matters",
        "Interviewer: What made you change careers? Woman: What I wanted was more freedom. It wasn't the money that attracted me; it was the chance to work outdoors. "
        "Interviewer: Was there a turning point? Woman: Yes. What happened was that my company moved to another city. It was then that I realised how unhappy I was. "
        "Interviewer: And what do you miss? Woman: The one thing I miss is my old team. All I need now is a few more customers.",
        [M("What did the woman want most?", ["more freedom", "more money", "a bigger team"], "more freedom"),
         M("What was the turning point?", ["The company moved to another city.", "She lost her job.", "She won a prize."], "The company moved to another city."),
         M("What does she miss?", ["her old team", "her salary", "the city"], "her old team"),
         TF("Money was the main reason she changed careers.", "False"), G("All she needs now is a few more ___.", "customers")]),
    "c1-concession-contrast": ("A mixed review",
        "Critic: Admittedly, the film looks beautiful. Nevertheless, the story is thin. Host: Granted, but surely the acting makes up for it? "
        "Critic: To some extent, yes. Even so, two hours is too long, however good the actors are. Host: Whereas the novel took time over each character, the film rushes. "
        "Critic: Precisely. Still, I would recommend it, if only for the music. Host: So, a qualified recommendation. Critic: Exactly.",
        [M("What is the critic's main complaint?", ["the thin story", "the music", "the acting"], "the thin story"),
         M("What does the critic like?", ["the music", "the length", "the ending"], "the music"),
         M("How does the film treat characters compared with the novel?", ["It rushes them.", "It develops them more.", "It ignores them."], "It rushes them."),
         TF("The critic does not recommend the film at all.", "False"), G("The critic gives a qualified ___.", "recommendation")]),
    "c1-participle-clauses": ("A travel story",
        "Speaker: Having missed the last bus, we decided to walk. Walking along the empty road, we noticed a light in the distance. "
        "Exhausted and hungry, we knocked on the door. The farmer, woken by the noise, came out holding a lamp. Having listened to our story, he invited us in. "
        "Seated by the fire, we drank hot tea. Warmed and rested, we thanked him and left at dawn.",
        [M("Why did they walk?", ["They had missed the last bus.", "They loved walking.", "Their car broke down."], "They had missed the last bus."),
         M("What did they notice on the road?", ["a light", "a house sign", "a car"], "a light"),
         M("What did the farmer do after hearing their story?", ["invited them in", "called the police", "sent them away"], "invited them in"),
         TF("They left the farm at midnight.", "False"), G("They drank hot ___ by the fire.", "tea")]),
    "c1-reporting-verbs": ("Press conference",
        "Reporter: The minister admitted that mistakes had been made. She denied having ignored the warnings, and she insisted on publishing the full report. "
        "Spokesman: The opposition accused the government of hiding facts, and they demanded that an inquiry be held. The minister promised to cooperate, "
        "but she warned them not to expect quick results. Reporter: Experts have suggested that reforms may take years.",
        [M("What did the minister admit?", ["Mistakes had been made.", "She ignored warnings.", "She would resign."], "Mistakes had been made."),
         M("What did the opposition demand?", ["an inquiry", "an election", "her resignation"], "an inquiry"),
         M("What did the minister warn them about?", ["not expecting quick results", "a tax rise", "a strike"], "not expecting quick results"),
         TF("The minister agreed that she had ignored the warnings.", "False"), G("Experts suggested reforms may take ___.", "years")]),
    "c1-subjunctive": ("Committee rules",
        "Chair: It is essential that every member be present on Monday. I suggest that the vote be postponed until the report is ready. "
        "Member: I insist that all documents be sent in advance. Chair: It is vital that nobody speak to the press before the decision. "
        "Member: If I were you, I'd propose that the meeting be held online. Chair: I recommend that we take that option, provided that it be recorded.",
        [M("When must every member be present?", ["on Monday", "on Friday", "next month"], "on Monday"),
         M("What does the chair suggest postponing?", ["the vote", "the report", "the meeting"], "the vote"),
         M("What must nobody do before the decision?", ["speak to the press", "send documents", "vote"], "speak to the press"),
         TF("The member wants documents sent after the meeting.", "False"), G("The chair recommends that the meeting be ___.", ["recorded", "held online"])]),
    "c1-past-modals-criticism": ("After the failure",
        "Manager: The launch was a disaster. We should have tested the app first. Developer: We could have asked more users, and we ought to have listened to the feedback. "
        "Manager: You needn't have rushed the release. Developer: I know. If we had waited, we might have avoided the crash. "
        "Manager: Still, you shouldn't blame yourself. We needn't have panicked either. Let's learn from it.",
        [M("What should they have done before the launch?", ["tested the app", "hired more staff", "lowered the price"], "tested the app"),
         M("What does the developer say about feedback?", ["They ought to have listened to it.", "They ignored it correctly.", "They never received any."], "They ought to have listened to it."),
         M("What might waiting have prevented?", ["the crash", "the cost", "the feedback"], "the crash"),
         TF("The manager wants the developer to take all the blame.", "False"), G("They should ___ from it.", "learn")]),
    # ---------------- C2 ----------------
    "c2-unreal-past": ("As if nothing had happened",
        "Man: He talks as though he owned the company. Woman: He behaves as if he'd never made a mistake in his life. Man: It's high time he admitted the truth. "
        "Woman: I'd rather he had told us before the audit. Man: Suppose he had told us, what would we have done? Woman: We would have stopped the project, and we would have saved millions. "
        "Man: Well, it's too late now. Woman: I wish I had checked the accounts myself.",
        [M("How does the man say the colleague behaves?", ["as if he owned the company", "as if he were ill", "as if he were afraid"], "as if he owned the company"),
         M("What would the woman have preferred?", ["He had told them before the audit.", "He had resigned.", "He had lied."], "He had told them before the audit."),
         M("What would they have saved?", ["millions", "a few jobs", "nothing"], "millions"),
         TF("The woman is glad she did not check the accounts.", "False"), G("The man says it is high ___ he admitted the truth.", "time")]),
    "c2-advanced-conditionals": ("A hypothetical merger",
        "Analyst: Were the merger to go ahead, we would see savings within a year. Executive: Should the regulators object, however, we might have to withdraw. "
        "Analyst: Had we moved earlier, we'd probably have avoided the delay. Executive: Supposing they approve, what happens to staff? "
        "Analyst: Provided that no jobs are cut, the unions will support us. Executive: Unless the share price drops, the board will agree. Otherwise we shall have to think again.",
        [M("When would savings appear if the merger went ahead?", ["within a year", "within five years", "immediately"], "within a year"),
         M("What might happen if regulators object?", ["They might withdraw.", "They would raise prices.", "They would merge anyway."], "They might withdraw."),
         M("When will the unions support the merger?", ["if no jobs are cut", "if wages rise", "if the board resigns"], "if no jobs are cut"),
         TF("The executive thinks the delay was unavoidable.", "Not Given"), G("Unless the share price ___, the board will agree.", ["drops", "falls"])]),
    "c2-modal-nuance": ("Reading between the lines",
        "Host: Your remark might be taken as criticism. Guest: It may well be, but I could hardly have been clearer. Host: One would think you'd choose your words more carefully. "
        "Guest: I dare say I should, and yet honesty will out. Host: You needn't be so blunt. Guest: Perhaps not, but one can't be too careful with the truth. "
        "Host: You might at least have warned us. Guest: I shall bear that in mind.",
        [M("How might the remark be taken?", ["as criticism", "as praise", "as a joke"], "as criticism"),
         M("What does the guest say about honesty?", ["It will out.", "It is dangerous.", "It is boring."], "It will out."),
         M("What does the host think the guest might have done?", ["warned them", "apologised", "left early"], "warned them"),
         TF("The guest promises never to be blunt again.", "False"), G("The guest says they will bear that in ___.", "mind")]),
    "c2-advanced-passives": ("A complex report",
        "Auditor: The funds are alleged to have been transferred abroad. Lawyer: They are understood to have been moved in secret, and the directors are reported to be under investigation. "
        "Auditor: He is said to have been seen leaving the building. Lawyer: The company is being investigated, and it has been made clear that no one will be spared. "
        "Auditor: He was made to resign. Lawyer: And he is rumoured to be planning to leave the country.",
        [M("Where were the funds allegedly transferred?", ["abroad", "to a charity", "to the bank"], "abroad"),
         M("What was the man made to do?", ["resign", "pay a fine", "testify"], "resign"),
         M("What is the man rumoured to be planning?", ["to leave the country", "to buy a company", "to retire"], "to leave the country"),
         TF("The directors are not under investigation.", "False"), G("It has been made ___ that no one will be spared.", "clear")]),
    "c2-fronting-emphasis": ("The turning point",
        "Narrator: Never had the village seen such a storm. Only then did the people understand the danger. Not a single house was left undamaged. "
        "Hardly had the rain stopped when the river burst its banks. Little did they know that worse was coming. So fierce was the wind that trees fell across every road. "
        "Under no circumstances should anyone have stayed, yet an old man refused to leave.",
        [M("What was unusual about the storm?", ["The village had never seen one so bad.", "It lasted a month.", "It came without rain."], "The village had never seen one so bad."),
         M("What happened as soon as the rain stopped?", ["The river burst its banks.", "The sun came out.", "People went home."], "The river burst its banks."),
         M("Who refused to leave?", ["an old man", "a farmer", "the mayor"], "an old man"),
         TF("Some houses were not damaged at all.", "False"), G("So fierce was the ___ that trees fell across every road.", "wind")]),
    "c2-focusing-adverbs": ("The scope of the project",
        "Director: Merely adding staff won't solve it. The problem lies chiefly in planning. Manager: Only the senior team had access to the data, which is largely why mistakes went unnoticed. "
        "Director: Even the best analysts can't work blind. Manager: Particularly in a project of this scale. Director: Above all, we need transparency. "
        "Manager: Precisely, and merely announcing it is not enough. We must actually share the figures.",
        [M("Where does the problem lie chiefly?", ["in planning", "in staffing", "in budget"], "in planning"),
         M("Who had access to the data?", ["only the senior team", "everyone", "nobody"], "only the senior team"),
         M("What do they need above all?", ["transparency", "more staff", "new software"], "transparency"),
         TF("The director believes adding staff will solve everything.", "False"), G("We must share the ___.", "figures")]),
    "c2-complex-noun-phrases": ("A policy briefing",
        "Speaker: The government's long-awaited decision to reform the national pension system has divided opinion. The widespread belief that younger workers will receive nothing is exaggerated. "
        "However, the steady increase in life expectancy, together with a shrinking workforce, puts severe pressure on public finances. "
        "The proposal to raise the retirement age by two years remains the most controversial element of the plan.",
        [M("What has divided opinion?", ["the decision to reform pensions", "a new tax", "a strike"], "the decision to reform pensions"),
         M("What does the speaker say about the belief that younger workers will get nothing?", ["It is exaggerated.", "It is accurate.", "It is new."], "It is exaggerated."),
         M("What is the most controversial element?", ["raising the retirement age", "cutting taxes", "closing offices"], "raising the retirement age"),
         TF("The proposal would raise the retirement age by ten years.", "False"), G("A shrinking ___ puts pressure on public finances.", "workforce")]),
    "c2-discourse-markers": ("A debate closing",
        "Chair: Notwithstanding the objections, I believe the motion should pass. Speaker: On the contrary, the evidence is hardly compelling. "
        "Chair: Be that as it may, we cannot delay further. Speaker: Granted, but in any case we should vote openly. Chair: To that end, I propose a show of hands. "
        "Speaker: Failing that, a written ballot. Chair: All things considered, a show of hands is faster. Speaker: Very well, subject to a recount if the result is close.",
        [M("What does the chair want the group to do?", ["pass the motion", "delay the vote", "reject it"], "pass the motion"),
         M("What does the speaker suggest if a show of hands fails?", ["a written ballot", "a delay", "a recount"], "a written ballot"),
         M("Why does the chair prefer a show of hands?", ["It is faster.", "It is secret.", "It is cheaper."], "It is faster."),
         TF("The speaker agrees the evidence is compelling.", "False"), G("The speaker accepts a show of hands, subject to a ___.", "recount")]),
}
