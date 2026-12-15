"""Level exam variants 2-10 for B1: listening (own recordings) and writing prompts. Variant 1 lives in exam_sections.py."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

LISTEN = [
    ("a train announcement", "галт тэрэгний мэдэгдэл",
     "Attention please. The train to Darkhan, which was due to leave at ten fifteen, has been delayed by twenty minutes because of a signal "
     "problem. It will now leave from platform four instead of platform two. Passengers with tickets for the dining car should show them to "
     "the staff at the door. We are sorry for the delay. The next train to Erdenet leaves at eleven thirty from platform one.",
     [M("Why is the train late?", ["bad weather", "a signal problem", "too many passengers"], "a signal problem"),
      M("Which platform does the Darkhan train use now?", ["platform one", "platform two", "platform four"], "platform four"),
      M("Who should show a ticket to the staff?", ["all passengers", "dining car passengers", "children"], "dining car passengers"),
      TF("The Erdenet train leaves at eleven thirty.", "True"),
      G("The Darkhan train is delayed by ___ minutes.", ["twenty", "20"])]),
    ("booking a hotel room", "зочид буудлын өрөө захиалах",
     "Receptionist: Good afternoon, Blue Sky Hotel. Guest: Hello, I'd like to book a double room for three nights from the fifth of May. "
     "Receptionist: Certainly. A double room is eighty dollars a night, and breakfast costs an extra eight dollars per person. Guest: Is there "
     "a room with a view of the mountains? Receptionist: Yes, on the fourth floor, but it's ten dollars more. Guest: That's fine. Could I also "
     "have a taxi from the airport? Receptionist: Of course, I'll arrange it. May I have your name? Guest: Tuya Adam.",
     [M("How many nights does the guest want?", ["two", "three", "five"], "three"),
      M("How much is a double room a night?", ["sixty dollars", "eighty dollars", "ninety dollars"], "eighty dollars"),
      M("What costs ten dollars more?", ["breakfast", "a taxi", "a mountain view"], "a mountain view"),
      TF("Breakfast is included in the room price.", "False"),
      G("The room with the view is on the ___ floor.", ["fourth", "4th"])]),
    ("a student talking about her day", "оюутны өдрийн тухай яриа",
     "My day starts early. I get up at six and go running in the park for half an hour. Then I have breakfast, usually rice and an egg, and take "
     "the bus to university. My classes begin at eight, and I have chemistry and English in the morning. At lunchtime I meet my friends in the "
     "canteen. In the afternoon I study in the library until five. In the evening I cook dinner for my brother and then I do my homework. I go "
     "to bed at eleven, which is probably too late.",
     [M("What does she do at six o'clock?", ["goes running", "goes to university", "cooks dinner"], "goes running"),
      M("How does she get to university?", ["by bus", "on foot", "by bike"], "by bus"),
      M("Where does she study in the afternoon?", ["in the canteen", "in the library", "at home"], "in the library"),
      TF("She thinks she goes to bed too late.", "True"),
      G("She cooks dinner for her ___.", ["brother", "her brother"])]),
    ("a weather forecast", "цаг агаарын мэдээ",
     "Here is the weather forecast for the weekend. On Saturday it will be cloudy in the morning with some rain in the north, but the sun "
     "will come out in the afternoon. Temperatures will reach eighteen degrees. On Sunday it will be much colder, with strong winds and "
     "temperatures of only nine degrees. There may be snow in the mountains in the evening. If you are planning a picnic, Saturday afternoon "
     "is the best time.",
     [M("What will the weather be like on Saturday morning?", ["sunny", "cloudy with some rain", "snowy"], "cloudy with some rain"),
      M("How warm will Saturday be?", ["nine degrees", "eighteen degrees", "twenty degrees"], "eighteen degrees"),
      M("What is the best time for a picnic?", ["Saturday afternoon", "Sunday morning", "Sunday evening"], "Saturday afternoon"),
      TF("Sunday will be warmer than Saturday.", "False"),
      G("There may be ___ in the mountains on Sunday evening.", ["snow"])]),
    ("joining a gym", "фитнесийн төвд элсэх",
     "Assistant: Hello, how can I help? Customer: I'd like to join the gym. What does it cost? Assistant: A monthly membership is forty "
     "thousand tugriks, or you can pay four hundred thousand for the whole year. Customer: Does that include the swimming pool? Assistant: "
     "Yes, and the classes too, such as yoga and dance. We're open from six in the morning until ten at night, except on Sundays when we close "
     "at six. Customer: Great. Can I try it first? Assistant: Of course, your first visit is free.",
     [M("How much is a monthly membership?", ["twenty thousand", "forty thousand", "four hundred thousand"], "forty thousand"),
      M("What is included in the price?", ["only the gym", "the pool and classes", "personal training"], "the pool and classes"),
      M("What time does the gym close on Sundays?", ["six in the evening", "ten at night", "it is closed"], "six in the evening"),
      TF("The customer must pay before the first visit.", "False"),
      G("The yearly membership costs four ___ thousand tugriks.", ["hundred"])]),
    ("a museum guide", "музейн хөтөч",
     "Welcome to the National Museum. The tour lasts about an hour. We start in the Stone Age room, where you can see tools that are more than "
     "ten thousand years old. After that we go upstairs to the room about the Mongol Empire. Please don't use flash when you take photos, and "
     "don't touch the objects. There is a café on the ground floor where you can have a break. The tour finishes in the gift shop, which closes "
     "at five o'clock.",
     [M("How long is the tour?", ["thirty minutes", "an hour", "two hours"], "an hour"),
      M("What is in the first room?", ["Stone Age tools", "paintings", "clothes"], "Stone Age tools"),
      M("What must visitors not do?", ["take photos", "use flash", "visit the café"], "use flash"),
      TF("The gift shop closes at five o'clock.", "True"),
      G("The café is on the ___ floor.", ["ground"])]),
    ("planning a birthday party", "төрсөн өдрийн үдэшлэг төлөвлөх",
     "Isabel: Shall we have Ella's birthday party at my flat, Daniel? Daniel: It's a bit small, Isabel. What about the restaurant near the park? Isabel: "
     "That's expensive. We could have a picnic instead, if the weather is good. Daniel: Good idea. I'll make a cake, and you can bring the "
     "drinks. Isabel: OK. How many people are coming? Daniel: About twelve. Isabel: Then we'll need a lot of sandwiches. I'll ask James to bring "
     "his speaker so we can have music. Let's meet at two o'clock on Saturday.",
     [M("Why do they not choose Isabel's flat?", ["It is too far.", "It is a bit small.", "It is dirty."], "It is a bit small."),
      M("Why not the restaurant?", ["It is expensive.", "It is closed.", "It is noisy."], "It is expensive."),
      M("Who will make the cake?", ["Isabel", "Daniel", "James"], "Daniel"),
      TF("About twelve people are coming.", "True"),
      G("They will meet at two o'clock on ___.", ["Saturday"])]),
    ("a phone message about a lost bag", "алдсан цүнхний тухай утасны мэдээ",
     "Hello, this is a message for Mr Ganzorig. We have found a black leather bag at the bus station. Inside there is a laptop, a blue notebook "
     "and a set of keys with a small red tag. We think it is yours because your name is written in the notebook. The lost property office is "
     "open from nine to four, Monday to Friday. Please bring some identification, such as your passport, when you come.",
     [M("Where was the bag found?", ["at the bus station", "at the airport", "in a taxi"], "at the bus station"),
      M("What colour is the notebook?", ["black", "blue", "red"], "blue"),
      M("How do they know the bag is his?", ["his name is in the notebook", "his photo is inside", "he phoned them"], "his name is in the notebook"),
      TF("The office is open at the weekend.", "False"),
      G("He should bring some ___, such as a passport.", ["identification", "ID"])]),
    ("choosing a course", "хичээл сонгох",
     "Adviser: So, you'd like to study something in the evenings? Student: Yes, I work during the day. I'm interested in photography or "
     "Spanish. Adviser: The photography course runs on Tuesdays and Thursdays for ten weeks and costs one hundred and twenty thousand. Spanish "
     "is on Mondays only, but it lasts for twenty weeks. Student: Which is better for beginners? Adviser: Both are, but the photography course "
     "needs a camera. Student: I don't have one, so I think I'll choose Spanish. Adviser: Good. You can pay at the office.",
     [M("Why does the student want evening classes?", ["He works during the day.", "He is ill.", "He lives far away."], "He works during the day."),
      M("How long is the photography course?", ["ten weeks", "twenty weeks", "one year"], "ten weeks"),
      M("Which course does he choose?", ["photography", "Spanish", "both"], "Spanish"),
      TF("Spanish classes are on Mondays.", "True"),
      G("The photography course needs a ___.", ["camera"])]),
]

WRITE = [
    ("Part 3 · Writing. Write an email to a friend about your last holiday. Say where you went, what you did and what you liked most, and invite your friend to go with you next time. Write at least 120 words.",
     "3-р хэсэг · Бичих. Найздаа сүүлийн амралтынхаа тухай имэйл бич. Хаана очсон, юу хийсэн, юу хамгийн их таалагдсан, дараагийн удаа хамт явахыг урь. 120-оос доошгүй үг.", 120),
    ("Part 3 · Writing. Write an email to your English teacher. Explain why you missed the last lesson, ask what homework you must do, and say when you can send it. Write at least 120 words.",
     "3-р хэсэг · Бичих. Англи хэлний багшдаа имэйл бич. Сүүлийн хичээлээ яагаад таслсанаа тайлбарла, ямар даалгавар хийхээ асуу, хэзээ илгээж чадахаа хэл. 120-оос доошгүй үг.", 120),
    ("Part 3 · Writing. Describe a person who has helped you in your life. Say who the person is, what they did, and why you are grateful. Write at least 120 words.",
     "3-р хэсэг · Бичих. Амьдралд чинь тусалсан нэг хүнийг дүрсэл. Тэр хэн бэ, юу хийсэн, яагаад талархаж байгаагаа бич. 120-оос доошгүй үг.", 120),
    ("Part 3 · Writing. Write about your favourite season. Explain what the weather is like, what people do, and why you prefer it to the other seasons. Write at least 120 words.",
     "3-р хэсэг · Бичих. Дуртай улирлынхаа тухай бич. Цаг агаар ямар, хүмүүс юу хийдэг, бусад улирлаас яагаад илүү дуртайгаа тайлбарла. 120-оос доошгүй үг.", 120),
    ("Part 3 · Writing. Write a letter to a hotel. You stayed there last week and left your phone in the room. Describe the phone, say where you think you left it, and ask them to send it to you. Write at least 120 words.",
     "3-р хэсэг · Бичих. Зочид буудалд захидал бич. Та өнгөрсөн долоо хоногт тэнд байхдаа утсаа өрөөндөө мартсан. Утсаа тодорхойлж, хаана мартсанаа хэлээд илгээхийг хүс. 120-оос доошгүй үг.", 120),
    ("Part 3 · Writing. Some people prefer to live in a city, others in the countryside. Which do you prefer? Give two or three reasons and an example. Write at least 130 words.",
     "3-р хэсэг · Бичих. Зарим хүн хотод, зарим нь хөдөөд амьдрахыг илүүд үздэг. Та аль нь илүү вэ? Хоёр, гурван шалтгаан, нэг жишээ өг. 130-аас доошгүй үг.", 130),
    ("Part 3 · Writing. Write an email to a new classmate. Introduce yourself, describe your hobbies, and suggest an activity you could do together this weekend. Write at least 120 words.",
     "3-р хэсэг · Бичих. Шинэ ангийнхандаа имэйл бич. Өөрийгөө танилцуул, хобби, сонирхлоо хэл, энэ амралтын өдөр хамт хийх зүйл санал болго. 120-оос доошгүй үг.", 120),
    ("Part 3 · Writing. Write about a meal you remember well. Say who you ate with, what you ate, where you were, and why you remember it. Write at least 120 words.",
     "3-р хэсэг · Бичих. Сайн санаж байгаа нэг хоолны тухай бич. Хэнтэй хамт, юу идсэн, хаана байсан, яагаад санаж байгаагаа бич. 120-оос доошгүй үг.", 120),
    ("Part 3 · Writing. Do you think children should have a mobile phone? Give your opinion with reasons and one example from your own experience. Write at least 130 words.",
     "3-р хэсэг · Бичих. Хүүхдүүд гар утастай байх ёстой гэж та боддог уу? Шалтгаан, өөрийн туршлагаас нэг жишээгээр санал бодлоо бич. 130-аас доошгүй үг.", 130),
]
