"""Level exam variants 2-10 for C1: listening (own recordings) and writing prompts."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

LISTEN = [
    ("a lecture on memory", "ой тогтоолтын тухай лекц",
     "It is commonly assumed that memory works like a recording device, storing events faithfully until we need them. Decades of research "
     "suggest otherwise. Each time we recall an event, we in effect reconstruct it, and details can be altered in the process. This is why "
     "eyewitnesses, however confident, are frequently mistaken. Far from being a flaw, some psychologists argue, this flexibility is useful, "
     "since it allows us to update our understanding as circumstances change. What it does mean is that vivid memories are not necessarily accurate ones.",
     [M("What is the common assumption about memory?", ["It works like a recording device.", "It improves with age.", "It is rarely accurate."], "It works like a recording device."),
      M("Why are eyewitnesses often mistaken?", ["They lie.", "Recalling an event changes it.", "They forget everything."], "Recalling an event changes it."),
      M("What do some psychologists say about this flexibility?", ["It is a serious flaw.", "It can be useful.", "It can be avoided."], "It can be useful."),
      TF("Vivid memories are always accurate.", "False"),
      G("Each time we recall an event, we in effect ___ it.", ["reconstruct"])]),
    ("an economist on tourism", "аялал жуулчлалын тухай эдийн засагч",
     "Tourism is often presented as an unmixed blessing for developing economies, yet the picture is more nuanced. It undeniably creates "
     "jobs, but many of them are seasonal and poorly paid. Moreover, a considerable share of the money spent by visitors never reaches the "
     "local community, because hotels and tour operators are frequently foreign-owned. Countries that have benefited most are those that "
     "have encouraged locally owned businesses and invested in training, rather than simply building resorts.",
     [M("How does the speaker see tourism?", ["as an unmixed blessing", "as more nuanced than often presented", "as harmful"], "as more nuanced than often presented"),
      M("What is the problem with many tourism jobs?", ["They are dangerous.", "They are seasonal and poorly paid.", "They are very few."], "They are seasonal and poorly paid."),
      M("Why does much of the money leave the country?", ["Hotels are often foreign-owned.", "Taxes are too high.", "Tourists pay in cash."], "Hotels are often foreign-owned."),
      TF("The most successful countries only built more resorts.", "False"),
      G("Successful countries invested in ___.", ["training"])]),
    ("an architect interview", "архитектортой ярилцлага",
     "Interviewer: Your latest building has divided opinion. Architect: Inevitably. It uses recycled steel and the facade changes colour with "
     "the light, which some find striking and others find garish. Interviewer: Do the critics concern you? Architect: Not unduly. A building "
     "that nobody argues about is probably forgettable. What matters more to me is whether people who work inside it are happy. Interviewer: "
     "And are they? Architect: Early surveys suggest absenteeism has fallen by a fifth, which I'd attribute chiefly to the natural light, "
     "although I wouldn't claim to have proved it.",
     [M("Why has the building divided opinion?", ["its cost", "its colour-changing facade", "its location"], "its colour-changing facade"),
      M("How does the architect feel about critics?", ["deeply hurt", "not unduly concerned", "angry"], "not unduly concerned"),
      M("What has changed among the people working inside?", ["absenteeism fell by a fifth", "salaries rose", "fewer people work there"], "absenteeism fell by a fifth"),
      TF("The architect claims to have proved the cause of the change.", "False"),
      G("The building uses recycled ___.", ["steel"])]),
    ("a debate on automation", "автоматжуулалтын тухай мэтгэлцээн",
     "Speaker A: Automation will inevitably destroy more jobs than it creates. Speaker B: History suggests otherwise. When looms were "
     "mechanised, weavers lost work, but entire new industries emerged. A: That's a comforting precedent, but it's different this time, "
     "because machines are now learning to do cognitive tasks, not just physical ones. B: Perhaps, but even so, the transition took "
     "decades, giving societies time to adapt. A: Which is precisely my point: this time we may not have decades. B: Then the priority "
     "should be retraining, not resistance.",
     [M("What example does Speaker B use?", ["the mechanisation of looms", "the invention of the internet", "the printing press"], "the mechanisation of looms"),
      M("Why does Speaker A think it is different now?", ["Machines learn cognitive tasks.", "Factories are closing.", "Wages are rising."], "Machines learn cognitive tasks."),
      M("What does Speaker B think is the priority?", ["banning machines", "retraining workers", "raising taxes"], "retraining workers"),
      TF("Both speakers agree that automation is harmless.", "False"),
      G("Speaker A fears we may not have ___ to adapt.", ["decades"])]),
    ("a report on urban gardens", "хотын цэцэрлэгийн тухай тайлан",
     "A recent report on urban gardening found that community plots deliver benefits well beyond the vegetables they produce. Residents "
     "who took part reported lower stress levels and a stronger sense of belonging, and several schools used the plots to teach children "
     "where food comes from. Nevertheless, the authors caution that such projects depend heavily on a handful of enthusiastic volunteers; "
     "when these move away, plots often fall into neglect. They therefore recommend modest, stable funding in preference to one-off grants.",
     [M("What did the report find about community plots?", ["Benefits extend beyond vegetables.", "They are too expensive.", "They need no care."], "Benefits extend beyond vegetables."),
      M("How did schools use the plots?", ["to sell produce", "to teach where food comes from", "to hold exams"], "to teach where food comes from"),
      M("What is the main risk?", ["bad soil", "dependence on a few volunteers", "pollution"], "dependence on a few volunteers"),
      TF("The authors prefer one-off grants.", "False"),
      G("They recommend modest, ___ funding.", ["stable"])]),
    ("a talk on negotiation", "хэлэлцээрийн тухай яриа",
     "Most people approach a negotiation as a contest in which one side must lose. Skilled negotiators, by contrast, look for options that "
     "benefit both parties. Imagine two sisters arguing over an orange: one wants the juice, the other the peel. Had they asked each other "
     "why they wanted it, both could have been satisfied completely. The lesson is to focus on interests rather than positions. Equally "
     "important is preparation: know your alternatives, so that you can walk away if the deal is poor.",
     [M("How do most people see negotiation?", ["as a contest", "as a friendship", "as a game of chance"], "as a contest"),
      M("What did the sisters want?", ["juice and peel respectively", "the same part", "money"], "juice and peel respectively"),
      M("What should negotiators focus on?", ["positions", "interests", "speed"], "interests"),
      TF("Preparation is described as unimportant.", "False"),
      G("Know your ___ so that you can walk away.", ["alternatives"])]),
    ("a news item on a library", "номын санг тухай мэдээ",
     "A library that was due to close next month has been given a reprieve after a campaign by local residents. The council had argued that "
     "visitor numbers had fallen by forty per cent and that the building needed expensive repairs. Campaigners countered that the figures "
     "ignored the many people who use the library's computers and study spaces without borrowing books. After a lengthy review, the council "
     "agreed to keep the library open for at least two more years, on condition that volunteers help run it.",
     [M("Why was the library due to close?", ["Visitor numbers fell and repairs were costly.", "It was too small.", "Nobody wanted it."], "Visitor numbers fell and repairs were costly."),
      M("What did campaigners point out?", ["Many users do not borrow books.", "The building was new.", "Books were free."], "Many users do not borrow books."),
      M("On what condition will it stay open?", ["Volunteers help run it.", "Fees are charged.", "It moves."], "Volunteers help run it."),
      TF("The library has been saved permanently.", "False"),
      G("The council agreed to keep it open for at least two more ___.", ["years"])]),
    ("an interview on minimalism", "минимализмын тухай ярилцлага",
     "Interviewer: You've written a book about owning fewer things. Is it about tidiness? Author: Not really. Tidiness is a by-product. "
     "What I'm interested in is attention. Every object we own demands a little of it, whether we're aware of it or not. Interviewer: "
     "Isn't it rather a luxury to choose to own less? Author: Fair challenge. For people with very little, minimalism would be an insult. "
     "But for those of us surrounded by more than we need, it's worth asking what all of it is for.",
     [M("What is the author mainly interested in?", ["tidiness", "attention", "money"], "attention"),
      M("What does the author say about tidiness?", ["It is the main goal.", "It is a by-product.", "It is a myth."], "It is a by-product."),
      M("What does the author concede?", ["Minimalism can seem a luxury.", "Minimalism is easy.", "The book failed."], "Minimalism can seem a luxury."),
      TF("The author thinks minimalism suits people with very little.", "False"),
      G("Every object we own demands a little of our ___.", ["attention"])]),
    ("a lecture on language change", "хэл өөрчлөгдөх тухай лекц",
     "Complaints that the young are ruining the language are almost as old as language itself. Yet linguists point out that change is not decay "
     "but the normal condition of any living tongue. Words acquire new meanings, grammar loosens in some places and tightens in others, and "
     "what sounds careless in one generation becomes standard in the next. The word 'nice', for instance, once meant foolish. Prescriptive "
     "rules can be useful in formal writing, but they should not be mistaken for laws of nature.",
     [M("What do linguists say about language change?", ["It is decay.", "It is normal for a living language.", "It can be stopped."], "It is normal for a living language."),
      M("What did 'nice' once mean?", ["kind", "foolish", "clean"], "foolish"),
      M("When are prescriptive rules useful?", ["in formal writing", "in conversation", "never"], "in formal writing"),
      TF("The lecturer says complaints about young people's language are recent.", "False"),
      G("What sounds careless in one generation becomes ___ in the next.", ["standard"])]),
]

WRITE = [
    ("Part 3 · Writing. 'Governments should invest more in public transport than in building new roads.' Evaluate this view, considering arguments on both sides, and reach a reasoned conclusion. Write at least 220 words.",
     "3-р хэсэг · Бичих. «Засгийн газар шинэ зам барихаас илүүтэй нийтийн тээвэрт хөрөнгө оруулах ёстой.» Энэ үзлийг хоёр талаас нь үнэлж, үндэслэлтэй дүгнэлт хий. 220-оос доошгүй үг.", 220),
    ("Part 3 · Writing. Write a report for a university on how to improve student wellbeing. Describe the current problems, suggest at least three measures and explain their likely effect. Write at least 220 words.",
     "3-р хэсэг · Бичих. Их сургуульд оюутны сэтгэл зүйн эрүүл мэндийг сайжруулах тухай илтгэл бич. Одоогийн асуудлыг тайлбарлаж, дор хаяж гурван арга хэмжээ санал болгож, үр дүнг тайлбарла. 220-оос доошгүй үг.", 220),
    ("Part 3 · Writing. 'The pursuit of economic growth should not come at the expense of the environment.' To what extent do you agree? Support your view with examples. Write at least 220 words.",
     "3-р хэсэг · Бичих. «Эдийн засгийн өсөлтийг байгаль орчны эсрэг хөөх ёсгүй.» Та хэр санал нийлэх вэ? Жишээгээр баталгаажуулна уу. 220-оос доошгүй үг.", 220),
    ("Part 3 · Writing. Some argue that fame brings more problems than benefits. Discuss the argument, consider whether it is justified and give your own conclusion. Write at least 220 words.",
     "3-р хэсэг · Бичих. Зарим хүн алдар нэр ашгаас илүү асуудал дагуулдаг гэж үздэг. Энэ аргументыг хэлэлцэж, үндэслэлтэй эсэхийг авч үзээд өөрийн дүгнэлтийг бич. 220-оос доошгүй үг.", 220),
    ("Part 3 · Writing. Write a proposal to your employer suggesting a four-day working week. Outline the benefits, anticipate objections and recommend how a trial could be run. Write at least 220 words.",
     "3-р хэсэг · Бичих. Ажил олгогчдоо 4 хоногийн ажлын долоо хоногийн санал бич. Ашиг тусыг тодорхойлж, эсэргүүцлийг урьдчилан харж, туршилтыг хэрхэн явуулахыг зөвлө. 220-оос доошгүй үг.", 220),
    ("Part 3 · Writing. 'Traditional skills such as handwriting are no longer worth teaching.' Critically assess this claim. Write at least 220 words.",
     "3-р хэсэг · Бичих. «Гар бичих мэт уламжлалт ур чадварыг заах шаардлагагүй болсон.» Энэ үзэл баримтлалыг шүүмжлэлтэй үнэл. 220-оос доошгүй үг.", 220),
    ("Part 3 · Writing. Describe a significant change in your country in the last twenty years and discuss whether its effects have been mostly positive or negative. Write at least 220 words.",
     "3-р хэсэг · Бичих. Сүүлийн хорин жилд улсад тань гарсан чухал өөрчлөлтийг дүрсэлж, үр нөлөө нь ерөнхийдөө эерэг үү, сөрөг үү гэдгийг хэлэлц. 220-оос доошгүй үг.", 220),
    ("Part 3 · Writing. Some believe that artificial intelligence will improve education; others fear it will weaken students' thinking. Evaluate both positions and state your own view. Write at least 220 words.",
     "3-р хэсэг · Бичих. Зарим хүн хиймэл оюун ухаан боловсролыг сайжруулна гэж, зарим нь сурагчдын сэтгэлгээг сулруулна гэж үздэг. Хоёр байр суурийг үнэлж, өөрийн үзлийг бич. 220-оос доошгүй үг.", 220),
    ("Part 3 · Writing. 'Cultural heritage sites should be open to as many tourists as possible.' Discuss the advantages and risks of this approach and recommend a balanced policy. Write at least 220 words.",
     "3-р хэсэг · Бичих. «Соёлын өвийн газрууд аль болох олон жуулчинд нээлттэй байх ёстой.» Энэ арга барилын давуу тал, эрсдэлийг хэлэлцэж, тэнцвэртэй бодлого санал болго. 220-оос доошгүй үг.", 220),
]
