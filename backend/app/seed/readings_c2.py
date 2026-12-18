"""C2 reading lessons (own texts, ~90-120 words). One per unit slug."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

READINGS = {
    "c2-tense-for-distance": ("A polite request",
        "I was wondering whether you might help me. I had hoped to speak to the director, but I gather she is abroad. I wanted to ask about the grant, which I understand was being reviewed last month. "
        "Would it be possible to send me an update? I was thinking of applying again next year, and I'd be grateful for any advice. If you could spare a few minutes, I'd really appreciate it. "
        "I realise you must be very busy, so please do not feel obliged to reply at once. I was just hoping that you might be able to point me in the right direction.",
        [M("Why does the writer write?", ["to ask for help", "to complain", "to apply for a job"], "to ask for help"), M("Where is the director?", ["abroad", "in a meeting", "on holiday at home"], "abroad"),
         TF("The writer demands an immediate reply.", "False"), M("What does the writer want?", ["an update and advice", "money", "a meeting today"], "an update and advice"), G("'I ___ wondering whether you might help me.'", "was")]),
    "c2-unreal-past": ("If only I had listened",
        "It's high time the council did something about the river. Residents would rather it were cleaned before summer, and some behave as if the problem did not exist. "
        "Suppose the flooding of last year had happened in winter: the damage would have been far worse. If only the warnings had been taken seriously, many homes might have been saved. "
        "One resident, Mr Jake, wishes he had moved his family earlier. 'I'd rather you didn't blame the weather,' he told the officials. 'It's time we admitted that we were simply unprepared.' "
        "The council insists it acted as though every warning mattered.",
        [M("What is 'high time'?", ["the council acting", "the summer", "the flood"], "the council acting"), M("What does Mr Jake wish?", ["he had moved earlier", "he had more money", "he lived elsewhere"], "he had moved earlier"),
         TF("The flooding happened in winter.", "False"), M("What does Mr Jake say they were?", ["unprepared", "lucky", "careless with money"], "unprepared"), G("It's high time the council ___ something.", "did")]),
    "c2-advanced-conditionals": ("Provided that, unless, but for",
        "Had the committee consulted staff earlier, the plan might have succeeded. As it was, but for the generosity of one donor, the project would have collapsed altogether. "
        "Should the funding fall short again, the museum will close, unless the city steps in. The director says she will stay on provided that conditions improve; otherwise she would sooner resign. "
        "Were the government to offer a guarantee, the donors would be reassured. Supposing it did, the museum could reopen by spring. "
        "Whether or not this happens, visitors have been told to expect delays.",
        [M("What saved the project?", ["one donor's generosity", "the government", "new staff"], "one donor's generosity"), M("When will the museum close?", ["if funding falls short again", "in spring", "next week"], "if funding falls short again"),
         TF("The director will stay whatever happens.", "False"), M("What would reassure the donors?", ["a government guarantee", "a new director", "lower prices"], "a government guarantee"), G("'___ the committee consulted staff earlier, the plan might have succeeded.'", "Had")]),
    "c2-modal-nuance": ("Could it be true?",
        "The new theory might well turn out to be correct, though few scientists will commit themselves. It could hardly be called proven. "
        "One researcher said the data may as well have been invented, so inconsistent were the results. Another thought the team couldn't have made such an error. "
        "'They must have checked,' she said. 'Then again, they might have been under pressure.' The lead author, who need not have published so soon, now admits that she ought to have waited. "
        "Some believe the result cannot possibly be repeated; others argue it just might.",
        [M("How do few scientists feel?", ["unwilling to commit", "certain", "angry"], "unwilling to commit"), M("What does the lead author admit?", ["she should have waited", "she invented data", "she was right"], "she should have waited"),
         TF("Everyone thinks the result can be repeated.", "False"), M("What might the team have been under?", ["pressure", "water", "investigation"], "pressure"), G("'It could ___ be called proven.'", "hardly")]),
    "c2-advanced-passives": ("The painting that was said to be lost",
        "The painting is thought to have been stolen in 1972 and is believed to have passed through several private hands. It was reported to be in Switzerland, but this has never been confirmed. "
        "Having been restored twice, it is now said to be in poor condition. The owner, who prefers not to be named, is understood to be negotiating with a museum. "
        "He is known to dislike publicity, and has been seen being escorted from an auction. Experts want it to be examined before it is sold, though they are unlikely to be allowed to see it. "
        "Meanwhile, rumours continue to be spread.",
        [M("When was the painting stolen?", ["1972", "1992", "2012"], "1972"), M("What is the owner understood to be doing?", ["negotiating with a museum", "hiding abroad", "restoring it"], "negotiating with a museum"),
         TF("It is confirmed that the painting is in Switzerland.", "False"), M("What do experts want?", ["to examine it", "to buy it", "to sell it"], "to examine it"), G("The painting is thought to have ___ stolen in 1972.", "been")]),
    "c2-verb-patterns": ("Getting people to cooperate",
        "A good manager makes people feel valued, lets them take decisions and gets them to cooperate. She will not have staff bullied, and she will not tolerate them being ignored. "
        "I watched her persuade a sceptical team to try a new system. She had them test it for a week, and she saw them gradually change their minds. "
        "Nobody forced anyone to join; she simply let the results speak. 'I dislike people being told what to do,' she said. 'I would sooner have them choose.' "
        "By the end of the month, the whole department had adopted it, and several staff were heard praising it.",
        [M("What does the manager let people do?", ["take decisions", "go home early", "choose salaries"], "take decisions"), M("What did she have the team do?", ["test the system", "write a report", "attend training"], "test the system"),
         TF("She forced everyone to join.", "False"), M("What would she sooner do?", ["let people choose", "tell them", "ignore them"], "let people choose"), G("She will not have staff ___.", "bullied")]),
    "c2-fronting-emphasis": ("Never before",
        "Never before has the city seen such crowds. Not only did the festival sell out, but it also broke every attendance record. Rarely do organisers expect so much success. "
        "Little did they know that the final night would draw twice as many people. So crowded were the streets that traffic stopped altogether. "
        "Only after midnight did the crowds begin to thin. Seldom has a local event attracted so much attention. At no point did the police lose control, and in no way was safety compromised. "
        "Next year, they say, will be even bigger.",
        [M("What happened to the festival?", ["it sold out", "it was cancelled", "it lost money"], "it sold out"), M("When did the crowds begin to thin?", ["after midnight", "at noon", "at dawn"], "after midnight"),
         TF("The police lost control.", "False"), M("What stopped?", ["traffic", "the music", "the rain"], "traffic"), G("'Little ___ they know the final night would draw twice as many.'", "did")]),
    "c2-focusing-adverbs": ("Only, even, just",
        "Only the director knew about the plan. She had even told her assistant to keep it quiet, and only a handful of people ever saw the documents. "
        "Just before the announcement, one journalist almost guessed the truth; he had merely noticed that the office lights were on late. "
        "Even then, nobody would have confirmed it. Fortunately, the company had simply wanted time to prepare. "
        "'We only asked for patience,' a spokesperson said. 'We never meant to mislead.' Mostly, staff were relieved, though some were frankly annoyed, and a few were, understandably, rather confused.",
        [M("Who knew about the plan?", ["only the director", "everybody", "the journalists"], "only the director"), M("What did the journalist notice?", ["lights on late", "documents", "a letter"], "lights on late"),
         TF("The company wanted to mislead people.", "False"), M("What did the company want?", ["time to prepare", "publicity", "money"], "time to prepare"), G("'We ___ asked for patience.'", "only")]),
    "c2-advanced-comparison": ("The more, the merrier?",
        "The more we travel, the smaller the world seems. Flights are no longer anything like as expensive as they once were, and nowhere is quite so remote as it used to be. "
        "By far the most popular destination is the coast, which is considerably busier than the mountains. Twice as many people now holiday abroad as did a decade ago. "
        "The greater the number of visitors, the heavier the pressure on local resources. Far from being a blessing, mass tourism is, in some towns, a burden. "
        "Not nearly as many residents benefit as one might expect.",
        [M("What is the most popular destination?", ["the coast", "the mountains", "the desert"], "the coast"), M("What does mass tourism do to resources?", ["puts pressure on them", "improves them", "ignores them"], "puts pressure on them"),
         TF("Flights are as expensive as they used to be.", "False"), M("How many people holiday abroad compared with a decade ago?", ["twice as many", "half as many", "the same"], "twice as many"), G("'The ___ we travel, the smaller the world seems.'", "more")]),
    "c2-complex-noun-phrases": ("A decision in the making",
        "The government's long-awaited decision to extend the controversial railway project has prompted a heated debate. Critics point to the project's escalating costs and the lack of any detailed environmental assessment. "
        "Supporters, however, emphasise the creation of thousands of well-paid jobs and the improvement of rural transport links. "
        "A spokesman said that the delay in publishing the final report was unavoidable. The opposition's call for an independent inquiry has so far been rejected. "
        "Whatever the outcome, the dispute over the railway shows no sign of ending.",
        [M("What has caused a heated debate?", ["the decision to extend the railway", "a tax rise", "a strike"], "the decision to extend the railway"), M("What do supporters emphasise?", ["jobs and transport links", "lower costs", "nature"], "jobs and transport links"),
         TF("An independent inquiry has been accepted.", "False"), M("What do critics mention?", ["escalating costs", "noise", "tickets"], "escalating costs"), G("'The ___ in publishing the final report was unavoidable.'", "delay")]),
    "c2-agreement-determiners": ("Everyone and everything",
        "Everyone in the committee was asked to give their view, and each of the members was given a minute to speak. Neither of the proposals was popular, though the majority were in favour of the second. "
        "The police are investigating, and the news is not good. A number of people have complained, but the number of complaints is still small. "
        "Economics is a difficult subject; the data are often incomplete. Either the manager or her assistants are going to attend. "
        "No one knows exactly how much money is missing, and none of the staff have been questioned yet.",
        [M("How long was each member given?", ["a minute", "an hour", "ten minutes"], "a minute"), M("Who is investigating?", ["the police", "the staff", "the manager"], "the police"),
         TF("The proposals were both very popular.", "False"), M("What is incomplete?", ["the data", "the staff", "the list"], "the data"), G("'The news ___ not good.'", "is")]),
    "c2-discourse-markers": ("The argument in brief",
        "Admittedly, the proposal has merits. Nonetheless, it raises serious doubts. For one thing, it is expensive; for another, it is untested. Granted, supporters argue that costs will fall. "
        "Be that as it may, no evidence has been offered. By and large, the public remains unconvinced. Notwithstanding these concerns, the council will vote next week. "
        "In the event of a rejection, the plan will be redrafted. To put it differently, nobody expects the matter to end here. On balance, a compromise seems the most likely outcome.",
        [M("What is the problem with the proposal?", ["expensive and untested", "too small", "too old"], "expensive and untested"), M("When will the council vote?", ["next week", "tomorrow", "in a year"], "next week"),
         TF("The public is convinced.", "False"), M("What seems the most likely outcome?", ["a compromise", "approval", "rejection"], "a compromise"), G("'___ these concerns, the council will vote next week.'", "Notwithstanding")]),
    "nuance-and-idiom": ("Reading between the lines",
        "When the director said the results were 'not bad', everyone understood that she was less than delighted. Her remark that the plan 'left something to be desired' was, in effect, a polite no. "
        "Colleagues learn to read between the lines. A friend of mine, who tends to understate, once described a disaster as 'a minor hiccup'. "
        "Others prefer to beat around the bush, avoiding the point altogether. 'It's a bit of a mixed bag,' they say, which usually means that nothing has gone well. "
        "In short, tone and idiom can say far more than the words themselves.",
        [M("What did 'not bad' really mean?", ["she was less than delighted", "she was delighted", "she was angry"], "she was less than delighted"), M("What did the friend call a disaster?", ["a minor hiccup", "a mixed bag", "a plan"], "a minor hiccup"),
         TF("The writer thinks only words matter.", "False"), M("What does 'beat around the bush' mean here?", ["avoid the point", "go outside", "be rude"], "avoid the point"), G("Colleagues learn to read between the ___.", "lines")]),
}
