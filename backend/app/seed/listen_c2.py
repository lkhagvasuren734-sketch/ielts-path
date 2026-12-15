"""C2 listening lessons, one per grammar unit (own content, English only). Long, dense recordings: implied meaning,
irony, and answers that need a whole stretch of speech rather than one phrase."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

LISTEN = {
    "c2-tense-for-distance": ("A tactful request",
        "Receptionist: Good morning, Dr Okafor's office. Caller: Good morning. I was wondering whether I could possibly rearrange my appointment. I was hoping to see her on Thursday rather than Tuesday. "
        "Receptionist: Let me see. I'm afraid Thursday is rather full. I was going to suggest Friday, if that would suit. Caller: I wondered if you might have anything in the afternoon, because I'd be travelling in the morning. "
        "Receptionist: Actually, I did have a cancellation come in just now. Would half past three be convenient? Caller: That would be perfect. I'd be very grateful. Receptionist: And could I take a contact number, in case anything changes? "
        "Caller: Of course. It's zero seven seven, four five two, nine one nine. Receptionist: Thank you. We'll see you on Friday.",
        [M("Which day does the caller finally get?", ["Friday", "Thursday", "Tuesday"], "Friday"),
         M("Why does the caller prefer the afternoon?", ["She'll be travelling in the morning.", "She works until noon.", "She dislikes mornings."], "She'll be travelling in the morning."),
         M("What time is the new appointment?", ["half past three", "half past two", "four o'clock"], "half past three"),
         TF("The receptionist had no free slots at all.", "False"), G("A cancellation had come in just ___.", "now")]),
    "c2-unreal-past": ("As if nothing had happened",
        "Man: He talks as though he owned the company. Woman: He behaves as if he'd never made a mistake in his life. Man: It's high time he admitted the truth. Woman: I'd rather he had told us before the audit. "
        "Man: Suppose he had told us, what would we have done? Woman: We would have stopped the project, and we would have saved millions. Man: Well, it's too late now. Woman: I wish I had checked the accounts myself. "
        "Man: Imagine if we had acted straight away. Woman: Don't torture yourself. It's not as if anyone had forced him to hide the figures, though one can't help feeling that someone ought to have noticed sooner.",
        [M("How does the man say his colleague behaves?", ["as if he owned the company", "as if he were ill", "as if he were afraid"], "as if he owned the company"),
         M("What would the woman have preferred?", ["He had told them before the audit.", "He had resigned.", "He had lied."], "He had told them before the audit."),
         M("What would they have saved?", ["millions", "a few jobs", "nothing"], "millions"),
         TF("The woman is glad she did not check the accounts.", "False"), G("The man says it is high ___ he admitted the truth.", "time")]),
    "c2-advanced-conditionals": ("A hypothetical merger",
        "Analyst: Were the merger to go ahead, we would see savings within a year. Executive: Should the regulators object, however, we might have to withdraw. Analyst: Had we moved earlier, we'd probably have avoided the delay. "
        "Executive: Supposing they approve, what happens to staff? Analyst: Provided that no jobs are cut, the unions will support us. Executive: Unless the share price drops, the board will agree. Otherwise we shall have to think again. "
        "Analyst: Were it not for the current uncertainty, I would advise acting immediately. Executive: Then let's revisit it next quarter, and should circumstances change, we can accelerate the timetable.",
        [M("When would savings appear if the merger went ahead?", ["within a year", "within five years", "immediately"], "within a year"),
         M("What might happen if regulators object?", ["They might withdraw.", "They would raise prices.", "They would merge anyway."], "They might withdraw."),
         M("When will the unions support the merger?", ["if no jobs are cut", "if wages rise", "if the board resigns"], "if no jobs are cut"),
         TF("The executive wants to act immediately.", "False"), G("The executive suggests revisiting the matter next ___.", "quarter")]),
    "c2-modal-nuance": ("Reading between the lines",
        "Host: Your remark might be taken as criticism. Guest: It may well be, but I could hardly have been clearer. Host: One would think you'd choose your words more carefully. "
        "Guest: I dare say I should, and yet honesty will out. Host: You needn't be so blunt. Guest: Perhaps not, but one can't be too careful with the truth. Host: You might at least have warned us. Guest: I shall bear that in mind. "
        "Host: Might I suggest a compromise? Guest: I wouldn't dream of refusing. I may be blunt, but I'm not unreasonable, and I would be only too happy to soften my wording.",
        [M("How might the remark be taken?", ["as criticism", "as praise", "as a joke"], "as criticism"),
         M("What does the guest say about honesty?", ["It will out.", "It is dangerous.", "It is boring."], "It will out."),
         M("What does the guest agree to at the end?", ["soften the wording", "apologise publicly", "leave"], "soften the wording"),
         TF("The guest refuses any compromise.", "False"), G("The guest says they will bear that in ___.", "mind")]),
    "c2-advanced-passives": ("A complex report",
        "Auditor: The funds are alleged to have been transferred abroad. Lawyer: They are understood to have been moved in secret, and the directors are reported to be under investigation. Auditor: He is said to have been seen leaving the building. "
        "Lawyer: The company is being investigated, and it has been made clear that no one will be spared. Auditor: He was made to resign. Lawyer: And he is rumoured to be planning to leave the country. "
        "Auditor: The matter is expected to be resolved by the end of the year. Lawyer: It is hoped that those responsible will be brought to justice, although it's widely felt that the process will be slow.",
        [M("Where were the funds allegedly transferred?", ["abroad", "to a charity", "to the bank"], "abroad"),
         M("What was the man made to do?", ["resign", "pay a fine", "testify"], "resign"),
         M("When is the matter expected to be resolved?", ["by the end of the year", "next week", "in five years"], "by the end of the year"),
         TF("The directors are not under investigation.", "False"), G("It has been made ___ that no one will be spared.", "clear")]),
    "c2-verb-patterns": ("A tough negotiation",
        "Negotiator: I can't help feeling that we're wasting time. Union rep: We agreed to meet halfway, but you keep refusing to move. Negotiator: I regret to say that the offer is final. Union rep: I remember being told the opposite in March. "
        "Negotiator: I'm afraid there's no point in arguing. Union rep: We'd better not forget that thousands of jobs are involved. Negotiator: I can't imagine the board agreeing to more. Union rep: We would sooner go on strike than accept a pay cut. "
        "Negotiator: I would hate to see that happen. Union rep: Then I suggest you ask them to reconsider. Negotiator: I'll go and see if they are willing to talk again.",
        [M("What does the union rep remember?", ["being told the opposite in March", "being offered a rise", "meeting the board"], "being told the opposite in March"),
         M("What would the union prefer to do rather than accept a pay cut?", ["go on strike", "resign", "negotiate again"], "go on strike"),
         M("What will the negotiator do at the end?", ["ask whether the board will talk again", "resign", "go on strike"], "ask whether the board will talk again"),
         TF("The negotiator says the offer is not final.", "False"), G("The union rep says: We'd better not ___ that thousands of jobs are involved.", "forget")]),
    "c2-fronting-emphasis": ("The turning point",
        "Narrator: Never had the village seen such a storm. Only then did the people understand the danger. Not a single house was left undamaged. Hardly had the rain stopped when the river burst its banks. "
        "Little did they know that worse was coming. So fierce was the wind that trees fell across every road. Under no circumstances should anyone have stayed, yet an old man refused to leave. "
        "Seldom has a community pulled together so quickly. Not until the following morning did the full extent of the damage become clear, and only then did help begin to arrive.",
        [M("What was unusual about the storm?", ["The village had never seen one so bad.", "It lasted a month.", "It came without rain."], "The village had never seen one so bad."),
         M("What happened as soon as the rain stopped?", ["The river burst its banks.", "The sun came out.", "People went home."], "The river burst its banks."),
         M("When did help begin to arrive?", ["after the damage became clear", "before the storm", "during the night"], "after the damage became clear"),
         TF("Some houses were not damaged at all.", "False"), G("So fierce was the ___ that trees fell across every road.", "wind")]),
    "c2-focusing-adverbs": ("The scope of the project",
        "Director: Merely adding staff won't solve it. The problem lies chiefly in planning. Manager: Only the senior team had access to the data, which is largely why mistakes went unnoticed. Director: Even the best analysts can't work blind. "
        "Manager: Particularly in a project of this scale. Director: Above all, we need transparency. Manager: Precisely, and merely announcing it is not enough. We must actually share the figures. "
        "Director: It is not merely a question of resources; it is, above all, a question of trust. Manager: And trust, once lost, can only be rebuilt through consistent and open behaviour.",
        [M("Where does the problem lie chiefly?", ["in planning", "in staffing", "in budget"], "in planning"),
         M("Who had access to the data?", ["only the senior team", "everyone", "nobody"], "only the senior team"),
         M("What do they need above all?", ["transparency", "more staff", "new software"], "transparency"),
         TF("The director believes adding staff will solve everything.", "False"), G("We must share the ___.", "figures")]),
    "c2-advanced-comparison": ("Comparing two cities",
        "Presenter: Today we compare two cities. Researcher: Lisbon is far less expensive than Paris, though not nearly as cheap as it was a decade ago. Rents there have risen roughly twice as fast as incomes. "
        "Presenter: Which is more crowded? Researcher: Paris is by far the denser of the two, with nothing like the open spaces Lisbon enjoys. Even so, the larger the city, the better its public transport tends to be. "
        "Presenter: Which would you live in? Researcher: The sooner I retire, the sooner it will be Lisbon, but the longer I work, the more likely it is to be Paris. Presenter: A decision of two halves!",
        [M("How have rents in Lisbon changed?", ["They rose about twice as fast as incomes.", "They fell.", "They stayed the same."], "They rose about twice as fast as incomes."),
         M("Which city is denser?", ["Paris", "Lisbon", "they are equal"], "Paris"),
         M("What is said about large cities?", ["Their public transport tends to be better.", "They are cheaper.", "They have more parks."], "Their public transport tends to be better."),
         TF("Lisbon is as cheap as it was ten years ago.", "False"), G("The researcher would live in Lisbon if he retired ___.", ["sooner", "early"])]),
    "c2-complex-noun-phrases": ("A policy briefing",
        "Speaker: The government's long-awaited decision to reform the national pension system has divided opinion. The widespread belief that younger workers will receive nothing is exaggerated. "
        "However, the steady increase in life expectancy, together with a shrinking workforce, puts severe pressure on public finances. The proposal to raise the retirement age by two years remains the most controversial element of the plan. "
        "The government's insistence that the reforms will not affect current pensioners has done little to calm the growing unease among those approaching retirement. Whether the compromise now under discussion will survive remains to be seen.",
        [M("What has divided opinion?", ["the decision to reform pensions", "a new tax", "a strike"], "the decision to reform pensions"),
         M("What does the speaker say about the belief that younger workers will get nothing?", ["It is exaggerated.", "It is accurate.", "It is new."], "It is exaggerated."),
         M("What is the most controversial element?", ["raising the retirement age", "cutting taxes", "closing offices"], "raising the retirement age"),
         TF("The proposal would raise the retirement age by ten years.", "False"), G("A shrinking ___ puts pressure on public finances.", "workforce")]),
    "c2-agreement-determiners": ("A committee report",
        "Chair: The committee has reached its decision. Each of the members has submitted a statement, and neither of the two proposals was rejected outright. Member: The majority of the staff are in favour, but the number of objections is growing. "
        "Chair: A number of people have raised concerns about the budget, and the number of those concerns is larger than expected. Member: None of the proposals is perfect, and everyone is aware of the risks. "
        "Chair: The police are investigating a leak, and the news has been reported widely. Member: Either option is acceptable to me, as long as the staff are consulted. Chair: Agreed. Neither the manager nor the directors were told in advance.",
        [M("How many proposals were mentioned?", ["two", "three", "one"], "two"),
         M("What have a number of people raised concerns about?", ["the budget", "the leak", "the staff"], "the budget"),
         M("What does the member insist on?", ["the staff being consulted", "a delay", "a vote"], "the staff being consulted"),
         TF("The directors were told in advance.", "False"), G("The police are investigating a ___.", "leak")]),
    "c2-discourse-markers": ("A debate closing",
        "Chair: Notwithstanding the objections, I believe the motion should pass. Speaker: On the contrary, the evidence is hardly compelling. Chair: Be that as it may, we cannot delay further. Speaker: Granted, but in any case we should vote openly. "
        "Chair: To that end, I propose a show of hands. Speaker: Failing that, a written ballot. Chair: All things considered, a show of hands is faster. Speaker: Very well, subject to a recount if the result is close. "
        "Chair: In the final analysis, the decision rests with the members, and I would urge you to consider not only the short-term inconvenience but also the long-term benefits of acting now.",
        [M("What does the chair want the group to do?", ["pass the motion", "delay the vote", "reject it"], "pass the motion"),
         M("What does the speaker suggest if a show of hands fails?", ["a written ballot", "a delay", "a recount"], "a written ballot"),
         M("Why does the chair prefer a show of hands?", ["It is faster.", "It is secret.", "It is cheaper."], "It is faster."),
         TF("The speaker agrees the evidence is compelling.", "False"), G("The speaker accepts a show of hands, subject to a ___.", "recount")]),
    "nuance-and-idiom": ("Radio debate",
        "Presenter: Tonight's question: is the four-day week a pipe dream? Economist: It's a bit of a double-edged sword. On the face of it, it's a no-brainer: happier staff, fewer sick days. "
        "But the proof of the pudding is in the eating, and the trials are still small. Union leader: With respect, you're sitting on the fence. Companies that tried it didn't lose a penny, and some have been going great guns ever since. "
        "Economist: I take your point, but one swallow doesn't make a summer. Union leader: Then let's not beat about the bush: the old model isn't working. Presenter: We'll have to agree to differ. After the break, we'll hear from a factory owner who has been burning the candle at both ends for years.",
        [M("What does the economist think about the four-day week?", ["It has both advantages and risks.", "It is clearly a failure.", "It is perfect."], "It has both advantages and risks."),
         M("What does the union leader accuse the economist of?", ["sitting on the fence", "exaggerating", "being rude"], "sitting on the fence"),
         M("What does the union leader say about the old model?", ["It isn't working.", "It is the best.", "It is cheaper."], "It isn't working."),
         TF("The presenter thinks the speakers agree.", "False"), G("After the break they'll hear from a ___ owner.", "factory")]),
}
