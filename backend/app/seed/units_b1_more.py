"""B1 units added after comparing the level with a published intermediate course's scope:
reported questions/commands/requests, may/might/could for possibility, narrative tenses. All own content."""
from app.seed.builder import fix as F
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF
from app.seed.builder import transform as T

REPORTED_Q = dict(
    slug="b1-reported-questions-commands", title="Reported questions, commands and requests", title_mn="Шууд бус яриа: асуулт, тушаал, хүсэлт", topic="reported_questions",
    summary="Report questions and orders: She asked me where I lived. He told me to sit down.", summary_mn="Асуулт, тушаалыг дамжуулах: She asked me where I lived. He told me to sit down.",
    rules=[("Reported questions", "Use the statement word order, no do/does/did and no question mark: 'Where do you live?' → She asked me where I lived. Tenses move back as in reported statements.",
            "Өгүүлбэрийн дараалал энгийн (do/does/did байхгүй, асуултын тэмдэггүй): She asked me where I lived."),
           ("Yes/no questions", "Use if or whether: 'Do you like coffee?' → He asked me if I liked coffee. 'Have you finished?' → She asked whether I had finished.", "Тийм/үгүй асуултад if эсвэл whether: He asked me if I liked coffee."),
           ("Commands and requests", "tell / ask / order + person + to + verb: 'Sit down!' → He told me to sit down. 'Please wait.' → She asked me to wait. Negative: 'Don't touch it!' → He told me not to touch it.", "tell / ask + хүн + to + үйл үг: He told me to sit down. Үгүйсгэл: not to touch.")],
    form=[("'Where do you work?' → He asked me where I worked.", "'Хаана ажилладаг вэ?' → Тэр надаас хаана ажилладагийг асуусан."), ("'Are you ready?' → She asked if I was ready.", "'Бэлэн үү?' → Тэр бэлэн эсэхийг минь асуусан."),
          ("'Close the door.' → He told me to close the door.", "'Хаалгаа хаа.' → Тэр хаалгаа хаа гэж хэлсэн."), ("'Please don't be late.' → She asked us not to be late.", "'Оройтохгүй байна уу.' → Тэр оройтохгүй байхыг хүссэн.")],
    examples=[("The police officer asked him what he was doing there.", "Цагдаа түүнээс тэнд юу хийж байгааг асуусан."), ("I asked her whether she had seen my keys.", "Би түүнээс миний түлхүүрийг харсан эсэхийг асуусан."),
              ("The teacher told us to open our books and not to talk.", "Багш бидэнд номоо нээж, ярихгүй байхыг хэлсэн.")],
    mistakes=[("She asked me where did I live.", "She asked me where I lived.", "Statement word order in reported questions.", "Шууд бус асуултад энгийн дараалал."), ("He asked me do I like tea.", "He asked me if I liked tea.", "Use if / whether for yes/no questions.", "Тийм/үгүй асуултад if / whether."),
              ("She told me close the window.", "She told me to close the window.", "tell + person + to + verb.", "tell + хүн + to + үйл үг.")],
    tips=[("say does not take a person with commands: use tell or ask. He said to me... is possible but less common.", "Тушаалд tell / ask ашигла."), ("Time and place words change: today → that day, here → there, now → then.", "Цаг, газрын үгс өөрчлөгдөнө: today → that day, here → there.")],
    mcq=[M("'Where do you live?' → She asked me where I ___.", ["lived", "live", "did live"], "lived"), M("'Do you like pizza?' → He asked me ___ I liked pizza.", ["if", "that", "what"], "if"),
         M("'Open the window.' → She told me ___ the window.", ["to open", "open", "opening"], "to open"), M("'Don't run!' → He told the children ___ run.", ["not to", "don't", "to not to"], "not to"),
         M("'What are you doing?' → She asked what I ___ doing.", ["was", "am", "were"], "was"), M("'Have you seen him?' → She asked if I ___ him.", ["had seen", "have seen", "saw has"], "had seen"),
         M("Which is correct?", ["He asked me where I worked.", "He asked me where did I work.", "He asked me where do I work."], "He asked me where I worked."), M("'Please wait here.' → She ___ me to wait there.", ["asked", "said", "told that"], "asked")],
    gaps=[G("'Why are you late?' → He asked me why I ___ late.", "was"), G("'Can you swim?' → She asked ___ I could swim.", ["if", "whether"]),
          G("'Sit down.' → The teacher told us ___ sit down.", "to"), G("'Don't touch it.' → He told me ___ to touch it.", "not")],
    fixes=[F("She asked me where did I live.", ["She asked me where I lived."]), F("He told me open the door.", ["He told me to open the door."])],
    trans=[T("Report: 'What time does the film start?' → She asked me what time the film ___.", ["started"]), T("Report: 'Turn off your phone.' → He told me ___ off my phone.", ["to turn"])],
    write=("Imagine a job interview. Write 6 sentences reporting the questions the interviewer asked you and the instructions you were given (e.g. She asked me why I wanted the job. She told me to wait outside).",
           "Ажлын ярилцлагыг төсөөлнө үү. Ярилцлага авагчийн асуусан асуулт, өгсөн зааврыг дамжуулсан 6 өгүүлбэр бичнэ үү (She asked me why I wanted the job. She told me to wait outside).", 70),
    speak=[("Think of a recent conversation. What did the other person ask you?", "Саяхан хийсэн ярианаасаа сана. Нөгөө хүн чамаас юу асуусан бэ?"), ("What did your teacher or boss tell you to do this week?", "Энэ долоо хоногт багш эсвэл дарга чинь юу хийхийг чамд хэлсэн бэ?")],
    read=("The interview",
          "Last Thursday Grace went for a job interview at a travel company. The manager asked her where she had studied and whether she had worked abroad. She said she had studied tourism in Ulaanbaatar and that she had worked in a hotel in Seoul for a year. "
          "Then the manager asked what she thought was the most important quality for a travel agent. Grace answered that it was patience. At the end the manager told her to wait outside for ten minutes. When she came back, she was asked to start on Monday.",
          [M("What did the manager ask first?", ["where she had studied", "how old she was", "what she ate"], "where she had studied"), M("Where had Grace worked abroad?", ["in a hotel in Seoul", "in a bank in Tokyo", "in a school in Berlin"], "in a hotel in Seoul"),
           M("What did Grace say was most important?", ["patience", "money", "speed"], "patience"), TF("She was told to start on Friday.", "False"), G("The manager told her to wait ___ for ten minutes.", "outside")]),
    listen=("What did the doctor say?",
            "Mum: What did the doctor say, Jake? Jake: She asked me how long I had had the cough. I said it had started a week ago. She asked if I was taking any medicine. I said no. "
            "Then she told me to rest for three days and to drink plenty of water. She also told me not to go to school until Monday. Mum: Did she ask you to come back? Jake: Yes, she asked me to come back in a week.",
            [M("What did the doctor ask about the cough?", ["how long he had had it", "where he got it", "who gave it"], "how long he had had it"), M("What did she tell him to do?", ["rest and drink water", "run every day", "eat chocolate"], "rest and drink water"),
             M("When can he go back to school?", ["on Monday", "tomorrow", "in a month"], "on Monday"), TF("The doctor gave him medicine.", "False"), G("She asked him to come back in a ___.", "week")]),
    check=[M("'Where is the station?' → He asked me where the station ___.", ["was", "is", "were"], "was"), M("'Are you tired?' → She asked ___ I was tired.", ["if", "that", "what"], "if"),
           G("'Be quiet.' → She told us ___ be quiet.", "to"), G("'Don't be late.' → He asked me ___ to be late.", "not"),
           F("He asked me what time was it.", ["He asked me what time it was."]), M("Which is correct?", ["She asked me whether I liked the film.", "She asked me did I like the film.", "She asked me that I liked the film."], "She asked me whether I liked the film."),
           T("Report: 'Why did you leave?' → She asked me why I ___.", ["had left", "left"]), M("tell / ask + person + ___", ["to + verb", "verb + -ing", "that + verb"], "to + verb")],
)

MAY_MIGHT = dict(
    slug="b1-may-might-could", title="may, might and could: possibility", title_mn="may, might, could: боломж", topic="possibility_modals",
    summary="Talk about things that are possible: It might rain. She may be at home. We could go by train.", summary_mn="Боломжит зүйлийн тухай ярих: It might rain. She may be at home. We could go by train.",
    rules=[("Future possibility", "may / might / could + base verb: It may rain tomorrow. I might go to the party. We could meet at six. All mean 'perhaps'. 'might' and 'could' feel a little less sure than 'may'.", "may / might / could + үндсэн хэлбэр: It may rain tomorrow. Бүгд 'магадгүй' гэсэн утгатай."),
           ("Negative", "may not / might not + verb: He might not come. We may not have time. (Don't use couldn't for this: 'could not' means 'was/is not able'.)", "may not / might not: He might not come. (couldn't энд тохирохгүй)"),
           ("Present and past possibility", "Now: She might be asleep. Past: He may have forgotten. They might have missed the bus. (might / may + have + past participle)", "Одоо: She might be asleep. Өнгөрсөн: He may have forgotten (may / might + have + past participle).")],
    form=[("It might snow tonight.", "Өнөө шөнө цас орж магадгүй."), ("I may not go to the gym today.", "Би өнөөдөр заал руу явахгүй байж магадгүй."),
          ("They could be at the cinema.", "Тэд кино театрт байж магадгүй."), ("She might have lost her phone.", "Тэр утсаа гээсэн байж магадгүй.")],
    examples=[("Take an umbrella. It might rain later.", "Шүхэр аваарай. Хожим бороо орж магадгүй."), ("I'm not sure where Jake is. He may be at work.", "Бат хаана байгааг сайн мэдэхгүй байна. Тэр ажил дээрээ байж магадгүй."),
              ("The shop is closed. They might have gone home early.", "Дэлгүүр хаалттай байна. Тэд эрт харьсан байж магадгүй.")],
    mistakes=[("It maybe rain.", "It may rain. / Maybe it will rain.", "may is a verb; maybe is an adverb.", "may нь үйл үг, maybe нь дайвар үг."), ("She might to come.", "She might come.", "No 'to' after modals.", "Модалын дараа to байхгүй."),
              ("He might went home.", "He might have gone home.", "might + have + past participle.", "might + have + past participle.")],
    tips=[("may be (two words) = verb: It may be true. maybe (one word) = perhaps: Maybe it's true.", "may be (хоёр үг) = үйл үг, maybe (нэг үг) = магадгүй."), ("For things you are sure about use will / won't / must.", "Итгэлтэй бол will / won't / must ашигла.")],
    mcq=[M("Take a coat. It ___ rain.", ["might", "might to", "maybe"], "might"), M("I ___ go out tonight. I'm not sure.", ["may", "will to", "am may"], "may"),
         M("He's not here. He ___ be ill.", ["could", "can to", "could to"], "could"), M("She ___ come. She told me she was very busy.", ["might not", "might no", "not might"], "might not"),
         M("They aren't answering. They ___ gone out.", ["might have", "might", "may has"], "might have"), M("Which is correct?", ["Maybe he is late.", "May be he is late.", "Maybe he may late."], "Maybe he is late."),
         M("Which means 'was not able to'?", ["couldn't", "might not", "may not"], "couldn't"), M("I ___ forgotten my keys. I can't find them.", ["may have", "may has", "may"], "may have")],
    gaps=[G("It ___ (might / rain) later, so take an umbrella.", "might rain"), G("I'm not sure. He ___ (may / be) at home.", "may be"),
          G("She ___ (might / not / know) the answer.", ["might not know", "might not"]), G("They ___ (could / miss) the train. They are late.", ["could have missed", "might have missed", "may have missed"])],
    fixes=[F("It maybe snow tomorrow.", ["It may snow tomorrow.", "Maybe it will snow tomorrow."]), F("She might to be late.", ["She might be late."])],
    trans=[T("Say it with a modal: Perhaps it will rain. → It ___ rain.", ["might", "may", "could"]), T("Past: Perhaps he forgot. → He might ___ forgotten.", ["have"])],
    write=("Write 6 sentences about your plans or the future: what might happen next year, next month or this weekend. Use may, might and could, and one negative (might not).",
           "Төлөвлөгөөнийхөө эсвэл ирээдүйн тухай 6 өгүүлбэр бичнэ үү: ирэх жил, сар, энэ амралтаар юу болж магадгүй вэ. may, might, could, мөн нэг үгүйсгэл (might not) ашигла.", 60),
    speak=[("What might you do next weekend? You are not sure yet.", "Ирэх амралтаар юу хийж магадгүй вэ? Одоохондоо мэдэхгүй."), ("Your friend is late. What might have happened?", "Найз чинь оройтож байна. Юу болсон байж магадгүй вэ?")],
    read=("Where is Ruby?",
          "Ruby didn't come to class today. Her friends talk about it. 'She might be ill,' says Megan. 'She was coughing yesterday.' Owen thinks she may have missed the bus. 'The buses are late when it snows,' he says. "
          "Ana says it could be something else: Ruby's brother is getting married this week, so she might be helping her family. Their teacher doesn't know the reason. 'We may hear from her later,' she says. 'She might not have her phone with her.'",
          [M("Why does Megan think Ruby is absent?", ["She might be ill.", "She is on holiday.", "She has a test."], "She might be ill."), M("What does Owen think?", ["She may have missed the bus.", "She is at the cinema.", "She moved house."], "She may have missed the bus."),
           M("What is happening in Ruby's family?", ["her brother's wedding", "a birthday", "a funeral"], "her brother's wedding"), TF("The teacher knows exactly why she is absent.", "False"), G("The teacher says they may ___ from her later.", "hear")]),
    listen=("Weekend plans",
            "Ann: What are you doing this weekend, Tom? Tom: I'm not sure. I might go hiking if the weather is nice. It could be cold, though. Ann: The forecast says it may snow on Sunday. "
            "Tom: Then I might stay at home and watch films. Or I could visit my parents. Ann: I may not be free on Saturday, but I could meet you on Sunday evening. Tom: Great. I might cook dinner.",
            [M("What might Tom do if the weather is nice?", ["go hiking", "go swimming", "work"], "go hiking"), M("What does the forecast say about Sunday?", ["It may snow.", "It will be hot.", "It will be sunny."], "It may snow."),
             M("When could Ann meet Tom?", ["on Sunday evening", "on Saturday morning", "on Friday"], "on Sunday evening"), TF("Ann is definitely free on Saturday.", "False"), G("Tom might ___ dinner.", "cook")]),
    check=[M("It ___ rain tomorrow. I'm not sure.", ["might", "will to", "maybe"], "might"), M("She's not answering. She ___ be asleep.", ["could", "could to", "maybe"], "could"),
           G("He ___ (might / not) come to the party.", ["might not", "may not"]), G("They ___ (may / leave) early. The house is empty.", ["may have left", "might have left"]),
           F("She might to come.", ["She might come."]), M("Which is correct?", ["Maybe it will snow.", "May be it will snow.", "It maybe will snow."], "Maybe it will snow."),
           M("might have + ?", ["past participle", "base verb", "-ing"], "past participle"), M("Which is more sure?", ["It will rain.", "It might rain.", "It could rain."], "It will rain.")],
)

NARRATIVE = dict(
    slug="b1-narrative-tenses", title="Narrative tenses: telling a story", title_mn="Түүх өгүүлэх цагууд", topic="narrative_tenses",
    summary="Combine past simple, past continuous, past perfect and passives to tell a story.", summary_mn="Past simple, past continuous, past perfect, passive-г хослуулж түүх өгүүлэх.",
    rules=[("Four tenses, four jobs", "Past simple: the main events (He opened the door). Past continuous: background and interrupted actions (It was raining. She was sleeping when the phone rang). Past perfect: what happened earlier (He had lost his keys). Passive: when the doer is unknown (The window had been broken).",
            "Past simple: үндсэн үйл явдал. Past continuous: арын дэвсгэр, тасалдсан үйлдэл. Past perfect: өмнө болсон. Passive: үйлдэгч мэдэгдэхгүй үед."),
           ("Linking words", "when, while, as, after, before, until, by the time, suddenly, then, in the end: While I was walking home, I saw a strange light. After I had eaten, I went to bed.", "when, while, as, after, before, suddenly, then, in the end зэрэг холбох үгс."),
           ("Setting the scene", "Start with the background (past continuous), then use past simple for what happened: It was a dark night and the wind was blowing. Suddenly, the door opened.", "Эхлээд дэвсгэрийг (past continuous), дараа нь юу болсныг (past simple).")],
    form=[("I was walking home when it started to rain.", "Би гэр лүүгээ алхаж яваад бороо орж эхэлсэн."), ("When we arrived, the film had already begun.", "Бид очиход кино аль хэдийн эхэлчихсэн байсан."),
          ("The car was stolen while we were sleeping.", "Бид унтаж байхад машиныг хулгайлсан."), ("After he had finished, he went to bed.", "Дуусгасныхаа дараа тэр унтсан.")],
    examples=[("It was snowing hard when the bus broke down. The passengers had left their bags at the front, and the driver was calling for help.", "Хүчтэй цас орж байхад автобус эвдэрсэн. Зорчигчид цүнхээ урд талд орхисон байсан бөгөөд жолооч тусламж дуудаж байв."),
              ("She was reading in the garden when she heard a noise. She stood up and looked round, but nobody was there.", "Тэр цэцэрлэгт ном уншиж байхдаа чимээ сонссон. Босож тойруулан харсан ч хэн ч байсангүй.")],
    mistakes=[("When I was arriving, the film started.", "When I arrived, the film had started.", "Use past simple for the main event and past perfect for the earlier one.", "Үндсэн үйл явдалд past simple, өмнөхөд past perfect."),
              ("While I walked, I saw him.", "While I was walking, I saw him.", "Use past continuous for the longer action.", "Урт үйлдэлд past continuous."),
              ("She had gone home and then she has seen it.", "She had gone home and then she saw it.", "Keep the story in the past.", "Түүхийг өнгөрсөн цагт хадгал.")],
    tips=[("Don't use past perfect for every past event. Use it only to show something happened before another past event.", "Past perfect-ийг зөвхөн өөр өнгөрсөн үйл явдлаас өмнө болсныг заахад ашигла."), ("Time words help: at first, then, after that, finally, in the end.", "Дараалал заах үгс: at first, then, after that, finally.")],
    mcq=[M("I ___ TV when the lights went out.", ["was watching", "watched", "had watched"], "was watching"), M("When she got to the station, the train ___.", ["had left", "was leaving", "leaves"], "had left"),
         M("The thief ___ while we were asleep.", ["came in", "had come in", "was come"], "came in"), M("She was sad because her bag ___.", ["had been stolen", "was stealing", "stole"], "had been stolen"),
         M("It was a cold night and the wind ___.", ["was blowing", "blew", "had blown"], "was blowing"), M("___ I was cooking, the phone rang.", ["While", "After", "Until"], "While"),
         M("After he ___ his homework, he went out.", ["had finished", "was finishing", "finishes"], "had finished"), M("The window ___ by someone before we arrived.", ["had been broken", "broke", "was breaking"], "had been broken")],
    gaps=[G("I ___ (walk) home when I met my old friend.", "was walking"), G("When we arrived, the shop ___ (already / close).", "had already closed"),
          G("The picture ___ (steal) during the night.", ["was stolen", "had been stolen"]), G("As soon as she ___ (hear) the news, she called me.", "heard")],
    fixes=[F("While I walked home, it started to rain.", ["While I was walking home, it started to rain."]), F("When I arrived, they already left.", ["When I arrived, they had already left."])],
    trans=[T("Join with when: I was sleeping. The phone rang. → I ___ sleeping when the phone rang.", ["was"]), T("Join with after: He ate dinner. He went out. → After he ___ dinner, he went out.", ["had eaten"])],
    write=("Write a short story (8 to 10 sentences) that begins: 'It was a quiet evening and I was ...'. Use past simple, past continuous, past perfect and at least one passive.",
           "'It was a quiet evening and I was ...' гэж эхэлсэн богино түүх (8-10 өгүүлбэр) бичнэ үү. Past simple, past continuous, past perfect болон дор хаяж нэг passive ашигла.", 90),
    speak=[("Tell a story about a time when something unexpected happened to you.", "Танд санаандгүй зүйл тохиолдсон нэг үеийн тухай түүх ярь."), ("Tell the story of a film or fairy tale you know. Use past tenses.", "Мэддэг кино эсвэл үлгэрийнхээ түүхийг өнгөрсөн цагаар ярь.")],
    read=("The lost passport",
          "It was a hot afternoon, and Tom was waiting at Seoul airport. He was reading a magazine when he realised that his passport had disappeared. He had put it in his jacket pocket in the taxi, but now the pocket was empty. "
          "He ran back to the entrance and asked the security guard. The guard said that a passport had been found near the taxi stand an hour earlier. While Tom was walking to the lost-and-found office, he saw a young woman. "
          "She was holding his passport. 'I found it on the ground,' she said, smiling. Tom thanked her and bought her a coffee. In the end he caught his plane, with five minutes to spare.",
          [M("What was Tom doing when he realised the problem?", ["reading a magazine", "drinking coffee", "sleeping"], "reading a magazine"), M("Where had he put his passport?", ["in his jacket pocket", "in his bag", "in the taxi's boot"], "in his jacket pocket"),
           M("Who found the passport?", ["a young woman", "the guard", "a taxi driver"], "a young woman"), TF("Tom missed his plane.", "False"), G("The passport had been found near the taxi ___.", "stand")]),
    listen=("A strange night",
            "Ann: Did you hear what happened last night? Tom: No, what? Ann: I was sleeping when I heard a loud noise downstairs. I got up and went to look. The back door had been opened, and the kitchen light was on. "
            "Tom: Oh no! Was anything stolen? Ann: No, nothing. But my cat was sitting on the table, and a plate had been broken. I think she had jumped on it. Tom: So it was only the cat! Ann: Yes. Then I closed the door and went back to bed.",
            [M("What was Ann doing when she heard the noise?", ["sleeping", "reading", "cooking"], "sleeping"), M("What had happened to the back door?", ["It had been opened.", "It had been painted.", "It was locked."], "It had been opened."),
             M("What was broken?", ["a plate", "a window", "a lamp"], "a plate"), TF("Something was stolen.", "False"), G("It was only the ___.", "cat")]),
    check=[M("I ___ when the phone rang.", ["was cooking", "cooked", "had cooked"], "was cooking"), M("When he came home, his wife ___ dinner.", ["had cooked", "was cooking has", "cooks"], "had cooked"),
           G("She ___ (look) out of the window when she saw the accident.", "was looking"), G("By the time we got there, the film ___ (start).", "had started"),
           F("When I was arriving, the bus left.", ["When I arrived, the bus had left.", "When I arrived, the bus left."]), M("Which gives background information?", ["It was raining.", "It rained.", "It had rained."], "It was raining."),
           M("Which shows the earlier event?", ["past perfect", "past continuous", "present simple"], "past perfect"), M("The car ___ while we were away.", ["was stolen", "stole", "was stealing"], "was stolen")],
)

UNITS = {u["slug"]: u for u in (REPORTED_Q, MAY_MIGHT, NARRATIVE)}
ORDER_MORE = ["b1-reported-questions-commands", "b1-may-might-could", "b1-narrative-tenses"]
