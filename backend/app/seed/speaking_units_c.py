"""Speaking lessons for the C1 and C2 grammar units: slug -> (title, title_mn, [(prompt, prompt_mn) x 3])."""

SPEAK_C = {
    # ---- C1 ----
    "c1-have-get": ("Have and get", "Have ба get", [
        ("Tell about something you had done for you, or something you got done: 'We had the kitchen redone.'", "Бусдаар хийлгэсэн зүйлийнхээ тухай ярь: 'We had the kitchen redone.'"),
        ("Describe a stressful day using get: 'I got stuck in traffic, got soaked, and got home late.'", "Стресстэй өдрөө get ашиглан дүрсэл: 'I got stuck in traffic, got soaked, and got home late.'"),
        ("Give three expressions with have and get that mean something different: have a go, get the point, have a word.", "Have, get-тэй өөр утгатай гурван хэллэг хэл: have a go, get the point, have a word."),
    ]),
    "c1-discourse-markers": ("Linking your ideas", "Санаагаа холбох", [
        ("Give your opinion on remote work. Use discourse markers: firstly, however, in addition, as a result, to sum up.", "Зайнаас ажиллахын талаар үзэл бодлоо хэл. firstly, however, in addition, as a result, to sum up зэрэг холбогч ашигла."),
        ("Explain a problem in your town in a clear order. Use 'to begin with', 'on top of that', 'consequently'.", "Хотын нэг асуудлыг тодорхой дарааллаар тайлбарла. 'to begin with', 'on top of that', 'consequently' ашигла."),
        ("Summarise a film or article with linkers of contrast and result. Speak for one minute without long pauses.", "Кино эсвэл өгүүллийг эсрэг, үр дүнгийн холбогчоор хураангуйл. Урт зогсолтгүй нэг минут ярь."),
    ]),
    "c1-habits-would-will": ("Habits, annoying and affectionate", "Зуршил, бухимдал, хайр", [
        ("Describe a person's typical habits: 'He will sit for hours and read. She would always bring us sweets.'", "Хүний ердийн зуршлыг дүрсэл: 'He will sit for hours and read. She would always bring us sweets.'"),
        ("Complain about an annoying habit with be always -ing or keep -ing: 'He's always leaving his bag here.'", "Бухимдуулдаг зуршлын талаар be always -ing эсвэл keep -ing ашиглан гомдол хэл: 'He's always leaving his bag here.'"),
        ("Talk about a family tradition from the past, using would and used to.", "Өнгөрсөн үеийн гэр бүлийн уламжлалынхаа тухай would, used to ашиглан ярь."),
    ]),
    "c1-pronouns-conjunctions": ("Which one? Whichever.", "Аль нь вэ? Аль ч байсан.", [
        ("Give opinions with 'whoever, whatever, whichever, whenever, wherever': 'Whoever wins deserves it.'", "'whoever, whatever, whichever, whenever, wherever' ашиглан үзэл бодол хэл: 'Whoever wins deserves it.'"),
        ("Compare two options with 'either... or', 'neither... nor', 'both... and'. Give three examples from your life.", "Хоёр сонголтыг 'either... or', 'neither... nor', 'both... and'-ээр харьцуул. Амьдралаасаа гурван жишээ хэл."),
        ("Explain a choice using 'as long as', 'unless', 'provided that' and 'in case'.", "Сонголтоо 'as long as', 'unless', 'provided that', 'in case' ашиглан тайлбарла."),
    ]),
    "c1-cleft-sentences": ("What I really need is...", "Надад үнэхээр хэрэгтэй зүйл бол...", [
        ("Say what matters most to you: 'What I value most is honesty. It was my teacher who inspired me.'", "Танд хамгийн чухал зүйлээ хэл: 'What I value most is honesty. It was my teacher who inspired me.'"),
        ("Correct someone: 'No, it wasn't in May that we met, it was in June.' Give three corrections.", "Хэн нэгнийг засаж хэл: 'No, it wasn't in May that we met, it was in June.' Гурван засвар хэл."),
        ("Describe what you want to change in your city with cleft sentences: 'What the city needs is better buses.'", "Хотдоо юуг өөрчлөхийг хүсэж буйгаа cleft өгүүлбэрээр дүрсэл: 'What the city needs is better buses.'"),
    ]),
    "c1-advanced-relative-clauses": ("Who, whose, which", "Who, whose, which", [
        ("Describe a person using a non-defining clause: 'My aunt, who lives in Paris, is a doctor.'", "Хүнийг non-defining өгүүлбэрээр дүрсэл: 'My aunt, who lives in Paris, is a doctor.'"),
        ("Make long sentences with 'whose', 'in which', 'to whom': 'The woman whose bag was stolen...'", "'whose', 'in which', 'to whom' ашиглан урт өгүүлбэр зохио: 'The woman whose bag was stolen...'"),
        ("Comment on a whole situation with 'which': 'He passed the exam, which surprised everyone.'", "Тохиолдлыг бүхэлд нь 'which'-ээр дүгнэ: 'He passed the exam, which surprised everyone.'"),
    ]),
    "c1-concession-contrast": ("Despite that, however", "Үүнийг үл харгалзан", [
        ("Talk about a plan with pros and cons: 'Although it is expensive, it is worth it. Whereas the first is cheap...'", "Давуу, сул талтай төлөвлөгөөний тухай ярь: 'Although it is expensive, it is worth it. Whereas the first is cheap...'"),
        ("Defend an unpopular opinion using 'despite', 'in spite of' and 'even though'.", "Алдартай биш үзэл бодлыг 'despite', 'in spite of', 'even though' ашиглан хамгаал."),
        ("Review a restaurant or film with concessions: 'Admittedly, it was slow, but nevertheless it moved me.'", "Ресторан эсвэл киног concession ашиглан үнэл: 'Admittedly, it was slow, but nevertheless it moved me.'"),
    ]),
    "c1-hedging": ("Softening what I say", "Үгээ зөөлрүүлэх", [
        ("Give a cautious opinion on a controversial topic: 'It seems that..., it could be argued that..., to some extent...'", "Маргаантай сэдвээр болгоомжтой үзэл бодол хэл: 'It seems that..., it could be argued that..., to some extent...'"),
        ("Disagree politely with a colleague, softening your words: 'I'm not sure I entirely agree, perhaps we might consider...'", "Хамтран ажиллагчтайгаа эелдгээр үл зөвшөөр, үгээ зөөлрүүлж: 'I'm not sure I entirely agree, perhaps we might consider...'"),
        ("Present a research finding without overclaiming: 'The results suggest, tend to, appear to...'", "Судалгааны дүнг хэтрүүлэлгүй танилцуул: 'The results suggest, tend to, appear to...'"),
    ]),
    "c1-participle-clauses": ("Having done it, feeling tired", "Хийчихсэн, ядарсан", [
        ("Tell a story with participle clauses: 'Walking home, I noticed a light. Having missed the bus, I decided to walk.'", "Participle clause ашиглан түүх ярь: 'Walking home, I noticed a light. Having missed the bus, I decided to walk.'"),
        ("Explain reasons in a short way: 'Not knowing the answer, she guessed. Tired of waiting, we left.'", "Шалтгааныг товчоор тайлбарла: 'Not knowing the answer, she guessed. Tired of waiting, we left.'"),
        ("Describe a photo with two actions at once: 'A man stands waiting, holding an umbrella.'", "Зургийг зэрэг хоёр үйлдлээр дүрсэл: 'A man stands waiting, holding an umbrella.'"),
    ]),
    "c1-reporting-verbs": ("Claim, insist, warn", "Мэдэгдэх, зүтгэх, сануулах", [
        ("Report an argument from a debate: 'She claimed that..., he insisted on..., they warned us against...'", "Мэтгэлцээний маргааныг дамжуул: 'She claimed that..., he insisted on..., they warned us against...'"),
        ("Report a speech: 'The mayor announced that..., he denied having..., she urged people to...'", "Үг хэлснийг дамжуул: 'The mayor announced that..., he denied having..., she urged people to...'"),
        ("Tell about a promise or an apology and report it with the correct pattern: 'He apologised for being late.'", "Амлалт эсвэл уучлалт гуйсныг зөв бүтэцтэй дамжуул: 'He apologised for being late.'"),
    ]),
    "c1-future-in-the-past": ("I was going to...", "Би ... гэж байсан", [
        ("Talk about plans that changed: 'I was going to study law, but I became a nurse.' Give three.", "Өөрчлөгдсөн төлөвлөгөөнийхөө тухай ярь: 'I was going to study law, but I became a nurse.' Гурвыг хэл."),
        ("Tell what you thought would happen but didn't: 'I thought it would be easy. It was about to start when...'", "Болно гэж бодсон боловч болоогүй зүйлээ ярь: 'I thought it would be easy. It was about to start when...'"),
        ("Describe a past moment and what was about to happen next.", "Өнгөрсөн мөчийг, дараа нь юу болох гэж байсныг дүрсэл."),
    ]),
    "c1-noun-clauses": ("What, whether, the fact that", "What, whether, the fact that", [
        ("Say what you don't know or are not sure about: 'I wonder whether..., What I can't understand is...'", "Мэдэхгүй, итгэлгүй зүйлээ хэл: 'I wonder whether..., What I can't understand is...'"),
        ("Give your opinion with 'the fact that': 'The fact that prices rise annoys me.' Give three.", "'the fact that' ашиглан үзэл бодол хэл: 'The fact that prices rise annoys me.' Гурвыг хэл."),
        ("Summarise a discussion: 'The question is whether..., what matters is how...'", "Хэлэлцүүлгийг хураангуйл: 'The question is whether..., what matters is how...'"),
    ]),
    "c1-subjunctive": ("It is essential that...", "Энэ нь чухал ... гэдэг нь", [
        ("Give formal advice to a company: 'I suggest that the manager be present. It is vital that each employee sign.'", "Компанид албан ёсны зөвлөгөө өг: 'I suggest that the manager be present. It is vital that each employee sign.'"),
        ("Make a formal request: 'We request that the report be sent by Friday.' Make three.", "Албан хүсэлт тавь: 'We request that the report be sent by Friday.' Гурвыг хэл."),
        ("Say what you wish or propose with 'If I were...' and 'I propose that he leave.'", "'If I were...', 'I propose that he leave.' ашиглан хүсэл, саналаа хэл."),
    ]),
    "c1-verb-object-patterns": ("Persuade someone to...", "Хэн нэгнийг ... болгох", [
        ("Say what other people made you do, let you do, and allowed you to do.", "Бусад хүн таныг юу хийлгэсэн, юу хийхийг зөвшөөрсөн, чөлөөлсөнийг хэл."),
        ("Persuade a friend to do something: 'I'll encourage you to apply. I'd advise you not to give up.'", "Найзаа ямар нэг зүйл хийхэд итгүүл: 'I'll encourage you to apply. I'd advise you not to give up.'"),
        ("Tell about a person who inspired or forced you to do something. Use verb + object + to / -ing.", "Таныг юм хийхэд урам өгсөн эсвэл албадсан хүний тухай ярь. Verb + object + to / -ing ашигла."),
    ]),
    "c1-permission-obligation": ("Allowed, required, needn't", "Зөвшөөрсөн, шаардсан, хэрэггүй", [
        ("Explain the rules at your school or workplace: 'You are required to..., you needn't..., you are not permitted to...'", "Сургууль, ажлын байрныхаа дүрмийг тайлбарла: 'You are required to..., you needn't..., you are not permitted to...'"),
        ("Compare rules in two countries about driving or working. Use should, ought to, must, have to.", "Хоёр улсын жолоодох, ажиллах дүрмийг харьцуул. should, ought to, must, have to ашигла."),
        ("Give a formal notice: 'Visitors are not allowed to..., all staff must...'", "Албан мэдэгдэл хэл: 'Visitors are not allowed to..., all staff must...'"),
    ]),
    "c1-past-modals-criticism": ("You should have...", "Чи ... байх ёстой байсан", [
        ("Criticise a plan that went wrong: 'They should have checked first. They needn't have rushed.'", "Муу болсон төлөвлөгөөг шүүмжил: 'They should have checked first. They needn't have rushed.'"),
        ("Talk about your regrets: 'I could have studied more. I shouldn't have said that.' Give three.", "Харамсдаг зүйлээ ярь: 'I could have studied more. I shouldn't have said that.' Гурвыг хэл."),
        ("Give feedback to a friend after a presentation using should have and could have, politely.", "Танилцуулгын дараа найздаа should have, could have ашиглан эелдгээр санал хэл."),
    ]),
    "c1-formal-future": ("Due to, about to, bound to", "Төлөвлөсөн, болох гэж буй, заавал болох", [
        ("Announce a schedule formally: 'The president is to arrive at nine. The train is due to leave at six.'", "Хуваарийг албан ёсоор мэдэгдэх: 'The president is to arrive at nine. The train is due to leave at six.'"),
        ("Say what is about to happen around you right now, and what is bound to happen soon.", "Эргэн тойронд яг одоо юу болох гэж буй, удахгүй юу заавал болохыг хэл."),
        ("Predict the next year in your field: 'The price is bound to go up. It is likely to...'", "Өөрийн салбарт ирэх жил юу болохыг таамагла: 'The price is bound to go up. It is likely to...'"),
    ]),
    "c1-compound-possessive-nouns": ("A friend's house, a car park", "Найзын гэр, машины зогсоол", [
        ("Describe your day with compound nouns: 'a bus stop, a coffee shop, a phone charger, a train ticket'.", "Өдрөө нийлмэл нэр үгээр дүрсэл: 'a bus stop, a coffee shop, a phone charger, a train ticket'."),
        ("Use possessives in different ways: 'my sister's husband, a friend of mine, the women's room, two hours' walk'.", "Эзэмшлийг янз бүрийн хэлбэрээр ашигла: 'my sister's husband, a friend of mine, the women's room, two hours' walk'."),
        ("Explain what these mean: 'a stone wall', 'a wall of stone', 'a day's work', 'a five-day week'.", "Эдгээр юу гэсэн үг болохыг тайлбарла: 'a stone wall', 'a wall of stone', 'a day's work', 'a five-day week'."),
    ]),
    "c1-ellipsis-substitution": ("So do I, I think so", "Би ч мөн, би тэгж бодож байна", [
        ("Answer quickly without repeating: 'Do you like coffee? I do. Can you swim? I can't.' Make five exchanges with a partner.", "Давтахгүйгээр хурдан хариул: 'Do you like coffee? I do. Can you swim? I can't.' Хамтрагчтайгаа тав солилц."),
        ("Agree and disagree with 'So do I, Neither do I, I hope so, I don't think so, I'd love to'.", "'So do I, Neither do I, I hope so, I don't think so, I'd love to' ашиглан санал нийлэх, нийлэхгүй байх."),
        ("Tell a story where you leave out repeated words: 'I wanted to go, but she didn't want to.'", "Давтагдсан үгээ орхиж түүх ярь: 'I wanted to go, but she didn't want to.'"),
    ]),
    # ---- C2 ----
    "c2-tense-for-distance": ("Polite and distant", "Эелдэг ба холдсон", [
        ("Make polite requests with past forms: 'I was wondering if you could help. I wanted to ask whether...'", "Өнгөрсөн цагийн хэлбэрээр эелдэг хүсэлт тавь: 'I was wondering if you could help. I wanted to ask whether...'"),
        ("Soften bad news to a customer: 'I'm afraid we won't be able to deliver. I thought you might prefer...'", "Үйлчлүүлэгчид муу мэдээг зөөлрүүлж хэл: 'I'm afraid we won't be able to deliver. I thought you might prefer...'"),
        ("Compare a direct and an indirect way to refuse an invitation.", "Урилгаас татгалзах шууд ба шууд бус аргыг харьцуул."),
    ]),
    "c2-unreal-past": ("It's high time, as if", "Цаг болсон, яг л ... юм шиг", [
        ("Say what you would prefer someone to do: 'I'd rather you didn't smoke. It's time we left.'", "Хэн нэгнийг юу хийгээсэй гэж хүсэхээ хэл: 'I'd rather you didn't smoke. It's time we left.'"),
        ("Describe someone's behaviour: 'He acts as if he owned the place. She talks as though she knew everything.'", "Хүний биеэ авч явахыг дүрсэл: 'He acts as if he owned the place. She talks as though she knew everything.'"),
        ("Suppose and imagine: 'Suppose you had a year free. Imagine if everyone had told the truth.'", "Төсөөл: 'Suppose you had a year free. Imagine if everyone had told the truth.'"),
    ]),
    "c2-advanced-conditionals": ("Were it not for, had I known", "Үгүй бол, мэдсэн бол", [
        ("Use inverted conditionals: 'Had I known, I would have called. Were it not for you, I'd have failed.' Make five.", "Урвуу нөхцөлт өгүүлбэр ашигла: 'Had I known, I would have called. Were it not for you, I'd have failed.' Тавыг хэл."),
        ("Set conditions for a deal with 'provided that', 'unless', 'on condition that', 'should you need'.", "Гэрээний нөхцөлийг 'provided that', 'unless', 'on condition that', 'should you need' ашиглан тавь."),
        ("Talk about a hypothetical situation in your career, mixing past and present results.", "Мэргэжлийн замынхаа таамаглалт нөхцөл байдлыг өнгөрсөн, одоогийн үр дүнг хольж ярь."),
    ]),
    "c2-modal-nuance": ("Might well, may as well", "Магадгүй, бас болно", [
        ("Express probability in degrees: 'It might well rain. It could hardly be worse. They may as well stay.'", "Магадлалыг зэргээр илэрхийл: 'It might well rain. It could hardly be worse. They may as well stay.'"),
        ("Give a nuanced opinion about a new law or idea using modal expressions.", "Шинэ хууль эсвэл санааны талаар модаль хэллэг ашиглан нарийн үзэл бодол хэл."),
        ("Comment on a past event: 'He can't have known. She might have been trying to help.'", "Өнгөрсөн үйл явдалд тайлбар хий: 'He can't have known. She might have been trying to help.'"),
    ]),
    "c2-advanced-passives": ("Being done, to be done, get done", "Хийгдэж байгаа, хийгдэх, хийгдэх", [
        ("Talk about what you hate: 'I hate being interrupted. I dislike being told what to do.'", "Үзэн яддаг зүйлийнхээ тухай ярь: 'I hate being interrupted. I dislike being told what to do.'"),
        ("Report a plan with the passive infinitive: 'The road is to be closed. The decision is thought to have been made.'", "Төлөвлөгөөг passive infinitive-ээр дамжуул: 'The road is to be closed. The decision is thought to have been made.'"),
        ("Describe an accident or an unlucky event with get: 'I got caught in the rain. The car got stolen.'", "Осол эсвэл азгүй явдлыг get ашиглан дүрсэл: 'I got caught in the rain. The car got stolen.'"),
    ]),
    "c2-verb-patterns": ("Make, let, have, get, see", "Make, let, have, get, see", [
        ("Say what your parents made you do and let you do as a child.", "Багад чинь эцэг эх чамайг юу хийлгэж, юу хийхийг зөвшөөрдөг байсныг хэл."),
        ("Tell what you had someone do or got someone to do, for example in a hotel or a shop.", "Зочид буудал, дэлгүүр гэх мэт газар хэн нэгэнд юу хийлгэснээ ярь."),
        ("Describe what you saw or heard happening in a street: 'I saw a man run, heard a child shouting.'", "Гудамжинд юу болж байгааг харсан, сонссоноо дүрсэл: 'I saw a man run, heard a child shouting.'"),
    ]),
    "c2-fronting-emphasis": ("Never have I seen...", "Хэзээ ч ... хараагүй", [
        ("Use negative inversion for emphasis: 'Never have I felt so tired. Not only did he win, but he also...' Make five.", "Онцлохын тулд үгүйсгэлийн урвуу ашигла: 'Never have I felt so tired. Not only did he win, but he also...' Тавыг хэл."),
        ("Describe a dramatic moment with fronting: 'In the doorway stood a stranger. Hardly had we sat down when...'", "Сэтгэл хөдөлгөм мөчийг өгүүлбэрийг эхэнд гаргаж дүрсэл: 'In the doorway stood a stranger. Hardly had we sat down when...'"),
        ("Make a speech opening: 'Little did I know... Only then did I realise...'", "Үгийн эхлэл хэл: 'Little did I know... Only then did I realise...'"),
    ]),
    "c2-focusing-adverbs": ("Only, even, just", "Зөвхөн, бүр, дөнгөж", [
        ("Say the same sentence with 'only' in different places and explain how the meaning changes: 'I only asked her.'", "Нэг өгүүлбэрт 'only'-г өөр өөр газар хийж утга хэрхэн өөрчлөгдөхийг тайлбарла: 'I only asked her.'"),
        ("Make surprising statements with 'even' and 'just': 'Even the teacher didn't know. I've just heard.'", "'even', 'just' ашиглан гэнэтийн мэдэгдэл хий: 'Even the teacher didn't know. I've just heard.'"),
        ("Comment on a situation with sentence adverbs: 'Frankly, surprisingly, unfortunately, apparently...'", "Нөхцөл байдалд өгүүлбэрийн дайвар үгээр тайлбар хий: 'Frankly, surprisingly, unfortunately, apparently...'"),
    ]),
    "c2-advanced-comparison": ("Not nearly as, twice as", "Бараг тийм биш, хоёр дахин", [
        ("Compare two things with 'twice as... as', 'not nearly as... as', 'by far the most...'.", "Хоёр зүйлийг 'twice as... as', 'not nearly as... as', 'by far the most...' ашиглан харьцуул."),
        ("Talk about change: 'The longer I stay, the less I want to leave. More and more people are...'", "Өөрчлөлтийн тухай ярь: 'The longer I stay, the less I want to leave. More and more people are...'"),
        ("Compare two ways of life or two cities in detail, with gradable and ungradable modifiers.", "Хоёр амьдралын хэв маяг эсвэл хотыг нарийн харьцуул."),
    ]),
    "c2-complex-noun-phrases": ("Dense and precise", "Нягт, тодорхой", [
        ("Say a long noun phrase: 'the rapid growth of online education in rural areas' and give four more.", "Урт нэрийн холбоо хэл: 'the rapid growth of online education in rural areas' ба дахин дөрвийг хэл."),
        ("Summarise an article in two sentences with noun phrases instead of verbs: 'The introduction of...' ", "Өгүүллийг үйл үгийн оронд нэрийн холбоогоор хоёр өгүүлбэрээр хураангуйл: 'The introduction of...'"),
        ("Explain a problem formally using nominalisation: 'The failure of the system led to the loss of data.'", "Асуудлыг nominalisation ашиглан албан ёсоор тайлбарла: 'The failure of the system led to the loss of data.'"),
    ]),
    "c2-agreement-determiners": ("Everyone is, the number of", "Бүгд нь ... байна, тоо", [
        ("Say sentences with tricky agreement: 'A number of students are..., the number of students is...'", "Хэцүү зохицол бүхий өгүүлбэр хэл: 'A number of students are..., the number of students is...'"),
        ("Talk about a team or a group: 'The committee has decided. The staff are unhappy.' What changes in different varieties of English?", "Баг, бүлгийн тухай ярь: 'The committee has decided. The staff are unhappy.' Англи хэлний янз бүрийн хувилбарт юу өөрчлөгддөг вэ?"),
        ("Present data in a formal way: 'Each of the participants was..., neither of the results is...'", "Өгөгдлийг албан ёсоор танилцуул: 'Each of the participants was..., neither of the results is...'"),
    ]),
    "c2-discourse-markers": ("Making a strong argument", "Хүчтэй үндэслэл гаргах", [
        ("Argue for or against a topic for one minute, using markers: 'On the one hand..., what is more..., by contrast..., all things considered...'", "Нэг сэдвийг нэг минут дэмжих эсвэл эсэргүүцэж, холбогч ашигла: 'On the one hand..., what is more..., by contrast..., all things considered...'"),
        ("Respond to a counter-argument: 'That may be so, but... Admittedly... Even so...'", "Эсрэг үндэслэлд хариул: 'That may be so, but... Admittedly... Even so...'"),
        ("Close a presentation: 'In conclusion, to recap, the upshot is that...' and invite questions.", "Танилцуулгаа төгсгө: 'In conclusion, to recap, the upshot is that...' Асуулт асуухыг урь."),
    ]),
}
