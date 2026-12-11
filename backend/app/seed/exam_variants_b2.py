"""Level exam variants 2-10 for B2: listening (own recordings) and writing prompts."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

LISTEN = [
    ("a talk on sleep", "нойрны тухай яриа",
     "Researchers who study sleep say that most adults need between seven and nine hours a night, yet a third of us regularly get less than "
     "six. The consequences are more serious than simply feeling tired. People who sleep badly find it harder to concentrate, and over time "
     "they are more likely to develop heart problems. One simple piece of advice is to keep a regular routine, going to bed and getting up at "
     "the same time even at weekends. Screens are another problem: the light from a phone tells the brain it is still daytime, so it is wise "
     "to switch devices off an hour before bed.",
     [M("How many hours do most adults need?", ["five to six", "seven to nine", "ten to eleven"], "seven to nine"),
      M("What happens to people who sleep badly over time?", ["They concentrate better.", "They may develop heart problems.", "They need less sleep."], "They may develop heart problems."),
      M("What does the speaker recommend about routine?", ["Sleep late at weekends.", "Keep the same times every day.", "Take a nap in the afternoon."], "Keep the same times every day."),
      TF("A third of adults regularly sleep less than six hours.", "True"),
      G("Devices should be switched off an ___ before bed.", ["hour"])]),
    ("an interview about a bakery", "талхны газрын тухай ярилцлага",
     "Interviewer: You opened your bakery only two years ago, and now you have three shops. How did it happen? Owner: Honestly, it surprised "
     "me. I started in my kitchen, selling bread to neighbours. When a food blogger wrote about us, orders tripled within a week. Interviewer: "
     "Was it difficult to expand? Owner: The hardest part was not the money but finding staff who care about quality. I'd rather have a small "
     "team who are proud of their work than a large one who are not. Interviewer: And your plans? Owner: We're not going to open more shops "
     "for the moment. Instead, we'll start delivering to offices.",
     [M("How did the business begin?", ["in a large factory", "in the owner's kitchen", "in a shop on the high street"], "in the owner's kitchen"),
      M("What caused orders to triple?", ["a price cut", "a food blogger's article", "a new shop"], "a food blogger's article"),
      M("What was the hardest part of expanding?", ["finding money", "finding careful staff", "finding customers"], "finding careful staff"),
      TF("The owner plans to open more shops soon.", "False"),
      G("The bakery will start delivering to ___.", ["offices"])]),
    ("a lecture on bees", "зөгийн тухай лекц",
     "Bees are responsible for pollinating about a third of the food we eat, which makes their decline a worry for farmers everywhere. "
     "Scientists point to several causes: the loss of wild flowers, diseases carried by tiny mites, and chemicals used on crops. No single "
     "factor explains the whole problem, which is why solutions are difficult. Some cities have responded by planting flowers on roofs and "
     "along roads. Although this helps, experts warn that it cannot replace the large natural areas that bees need. Individuals can contribute "
     "simply by leaving part of their garden wild.",
     [M("What proportion of our food do bees help to pollinate?", ["a tenth", "a third", "a half"], "a third"),
      M("Which is NOT mentioned as a cause of decline?", ["loss of wild flowers", "mites", "cold winters"], "cold winters"),
      M("What do experts say about roof gardens?", ["They solve the problem.", "They help but are not enough.", "They harm the bees."], "They help but are not enough."),
      TF("Scientists have found one single cause of the decline.", "False"),
      G("Individuals can leave part of their garden ___.", ["wild"])]),
    ("a conversation about a trip", "аялалын тухай яриа",
     "Ariuna: How was your trip to Japan? Gantulga: Fantastic, though I'd underestimated how expensive it would be. Food was fine, but "
     "accommodation cost twice what I'd budgeted. Ariuna: Did you manage to see much? Gantulga: Quite a lot. We spent four days in Tokyo and "
     "three in Kyoto. I preferred Kyoto, which was calmer and had more old temples. The only problem was the language. Hardly anyone spoke "
     "English outside the big hotels, so we relied on a translation app. Ariuna: I'd love to go. Gantulga: Go in autumn; the leaves are "
     "spectacular and it isn't as hot as in summer.",
     [M("What surprised Gantulga about the trip?", ["the food", "the cost of accommodation", "the weather"], "the cost of accommodation"),
      M("Which city did he prefer?", ["Tokyo", "Kyoto", "Osaka"], "Kyoto"),
      M("How did they cope with the language problem?", ["They used a translation app.", "They hired a guide.", "They spoke English."], "They used a translation app."),
      TF("They spent more days in Kyoto than in Tokyo.", "False"),
      G("He advises going in ___.", ["autumn"])]),
    ("a university announcement", "их сургуулийн мэдэгдэл",
     "Good morning, everyone. A few changes to the library arrangements this term. From Monday, the library will stay open until midnight "
     "during the exam period, but the silent study area on the second floor will close at ten. You can now book group study rooms online, "
     "though each booking is limited to two hours. Finally, if you have borrowed books that are overdue, the fine has increased from fifty "
     "to one hundred tugriks a day, so please return them promptly. Details are on the university website.",
     [M("When will the library close during exams?", ["at ten", "at midnight", "at six"], "at midnight"),
      M("What is the maximum length of a group room booking?", ["one hour", "two hours", "four hours"], "two hours"),
      M("What has changed about fines?", ["They have been removed.", "They have doubled.", "They are paid online."], "They have doubled."),
      TF("The silent study area stays open until midnight.", "False"),
      G("Details are on the university ___.", ["website"])]),
    ("a radio report on cycling", "дугуйн тухай радио мэдээ",
     "The city council has announced plans to build thirty kilometres of new cycle lanes by the end of next year. Supporters argue that this "
     "will reduce traffic and improve air quality. However, some shop owners are concerned that removing parking spaces will drive customers "
     "away. The council says it will hold a series of public meetings before work begins, and a trial on one main street will start in "
     "March. If the trial is successful, the scheme will be extended across the city.",
     [M("How many kilometres of cycle lanes are planned?", ["thirteen", "thirty", "three hundred"], "thirty"),
      M("What worry do shop owners have?", ["more noise", "fewer parking spaces", "higher taxes"], "fewer parking spaces"),
      M("What will happen in March?", ["Work will finish.", "A trial will start.", "Meetings will end."], "A trial will start."),
      TF("The council will start work without consulting the public.", "False"),
      G("If the trial succeeds, the scheme will be ___ across the city.", ["extended"])]),
    ("advice on job interviews", "ажлын ярилцлагын зөвлөгөө",
     "Many candidates assume that the interview is mainly a test of what they know. In fact, employers often decide within the first few "
     "minutes whether they like a person. So preparation matters. Research the company, so that you can ask intelligent questions at the end. "
     "Practise answering common questions aloud, but don't memorise answers word for word, because that sounds unnatural. On the day, arrive "
     "ten minutes early, and remember that a smile costs nothing. Finally, always send a short thank-you email afterwards; surprisingly few "
     "people do, and it makes a good impression.",
     [M("When do employers often form an opinion?", ["after the interview", "within the first few minutes", "after reading the CV"], "within the first few minutes"),
      M("Why research the company?", ["to ask good questions", "to ask about salary", "to avoid questions"], "to ask good questions"),
      M("What is the advice on practising answers?", ["Memorise them exactly.", "Practise aloud but don't memorise.", "Don't practise."], "Practise aloud but don't memorise."),
      TF("Most candidates send a thank-you email.", "False"),
      G("Candidates should arrive ten minutes ___.", ["early"])]),
    ("a museum of science", "шинжлэх ухааны музей",
     "Our new science museum has been designed to be hands-on. Instead of reading long explanations, visitors can build a bridge, test "
     "their reaction speed and even make a small cloud. The most popular exhibit is the earthquake room, where the floor shakes at different "
     "strengths. Children under five can't enter it, but there's a soft play area for them. Tickets are twelve thousand tugriks for adults and "
     "half price for students. On the first Sunday of every month, entrance is free for everyone.",
     [M("What is the museum's main idea?", ["reading explanations", "learning by doing", "watching films"], "learning by doing"),
      M("What is the most popular exhibit?", ["the cloud machine", "the earthquake room", "the bridge"], "the earthquake room"),
      M("How much is a student ticket?", ["free", "six thousand", "twelve thousand"], "six thousand"),
      TF("Entrance is free on the first Sunday of each month.", "True"),
      G("Children under ___ cannot enter the earthquake room.", ["five", "5"])]),
    ("a discussion about studying abroad", "гадаадад суралцах тухай яриа",
     "Tutor: So, have you decided whether to apply abroad? Student: I'm torn. On the one hand, a foreign degree would help my career. On the "
     "other, the fees are enormous, and I'd be away from my family. Tutor: Have you considered a scholarship? Student: I have, but the "
     "competition is fierce. Tutor: True, but you've got excellent grades. My advice is to apply to both options. Student: You mean a foreign "
     "university and one at home? Tutor: Exactly. Then you can decide when you know your results. Student: That's sensible. I'll start the "
     "applications this weekend.",
     [M("Why is the student unsure?", ["The grades are low.", "The fees are very high and family is far.", "The tutor disagrees."], "The fees are very high and family is far."),
      M("What does the tutor say about the scholarship?", ["It is easy to get.", "Competition is fierce but grades are good.", "It is not available."], "Competition is fierce but grades are good."),
      M("What does the tutor advise?", ["Apply to both a foreign and a local university.", "Wait a year.", "Choose abroad immediately."], "Apply to both a foreign and a local university."),
      TF("The student refuses the advice.", "False"),
      G("The student will start the applications this ___.", ["weekend"])]),
]

WRITE = [
    ("Part 3 · Writing. 'Young people today spend too much time on social media.' To what extent do you agree or disagree? Give reasons and examples. Write at least 200 words.",
     "3-р хэсэг · Бичих. «Өнөөгийн залуус нийгмийн сүлжээнд хэт их цаг зарцуулдаг.» Та үүнтэй хэр санал нийлэх вэ? Шалтгаан, жишээ өг. 200-аас доошгүй үг.", 200),
    ("Part 3 · Writing. Some people believe that all students should learn a practical skill, such as cooking or first aid, at school. Discuss both views and give your opinion. Write at least 200 words.",
     "3-р хэсэг · Бичих. Зарим хүн бүх сурагч сургууль дээр хоол хийх, анхны тусламж зэрэг практик ур чадвар сурах ёстой гэж үздэг. Хоёр талыг авч үзээд өөрийн саналыг бич. 200-аас доошгүй үг.", 200),
    ("Part 3 · Writing. Write a formal letter to a local council complaining about noise from a building site near your home. Explain the problem, say how it affects you and suggest a solution. Write at least 180 words.",
     "3-р хэсэг · Бичих. Орон нутгийн захиргаанд гэрийнхээ ойролцоох барилгын талбайн дуу шуугианы талаар албан захидал бич. Асуудлыг тайлбарлаж, танд хэрхэн нөлөөлж байгаа, шийдлийг санал болго. 180-аас доошгүй үг.", 180),
    ("Part 3 · Writing. What are the advantages and disadvantages of working from home? Give your own opinion and examples. Write at least 200 words.",
     "3-р хэсэг · Бичих. Гэрээсээ ажиллахын давуу болон сул тал юу вэ? Өөрийн санал, жишээгээ өг. 200-аас доошгүй үг.", 200),
    ("Part 3 · Writing. Write a review of a film, book or restaurant you know well. Describe it, say what was good and bad, and say whether you would recommend it. Write at least 180 words.",
     "3-р хэсэг · Бичих. Сайн мэдэх кино, ном эсвэл ресторанд тайлан бич. Тодорхойлж, сайн ба муу талыг хэлээд зөвлөх эсэхээ бич. 180-аас доошгүй үг.", 180),
    ("Part 3 · Writing. 'It is better to rent a home than to buy one.' Do you agree or disagree? Give reasons and examples. Write at least 200 words.",
     "3-р хэсэг · Бичих. «Орон сууц худалдаж авснаас түрээслэх нь дээр.» Та санал нийлэх үү? Шалтгаан, жишээ өг. 200-аас доошгүй үг.", 200),
    ("Part 3 · Writing. Many cities have a problem with air pollution. What are the main causes, and what can individuals and governments do about it? Write at least 200 words.",
     "3-р хэсэг · Бичих. Олон хотод агаарын бохирдол асуудал болдог. Гол шалтгаан юу вэ, хувь хүн болон засгийн газар юу хийж чадах вэ? 200-аас доошгүй үг.", 200),
    ("Part 3 · Writing. Write an article for a student magazine about how to study effectively. Give at least three practical tips and explain why each one works. Write at least 180 words.",
     "3-р хэсэг · Бичих. Оюутны сэтгүүлд үр дүнтэй суралцах тухай нийтлэл бич. Дор хаяж гурван практик зөвлөгөө өгч, тус бүр яагаад ажилладгийг тайлбарла. 180-аас доошгүй үг.", 180),
    ("Part 3 · Writing. Some people think university education should be free for everyone. Others think students should pay. Discuss both views and say which you prefer. Write at least 200 words.",
     "3-р хэсэг · Бичих. Зарим хүн их сургуулийн боловсрол хүн бүрт үнэгүй байх ёстой гэж үздэг, зарим нь оюутнууд төлөх ёстой гэдэг. Хоёр талыг авч үзээд аль нь дээр гэж үзэж байгаагаа бич. 200-аас доошгүй үг.", 200),
]
