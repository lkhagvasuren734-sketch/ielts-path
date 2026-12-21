"""A speaking lesson for the A1 and A2 grammar units that had none: three short prompts that use the unit's grammar.
slug -> (title, title_mn, [(prompt, prompt_mn), ...])"""

SPEAK = {
    # ---- A1 ----
    "a1-articles-plurals": ("Things around you", "Эргэн тойрныхоо зүйлс", [
        ("Look around you. Say three things you can see. Use a / an: 'I can see a table.'", "Эргэн тойрноо харна уу. Харагдаж буй гурван зүйлээ нэрлэ. a / an ашигла: 'I can see a table.'"),
        ("Say what is in your bag. Use plurals: 'I have two books and three pens.'", "Цүнхэнд чинь юу байгааг ярь. Олон тоо ашигла: 'I have two books and three pens.'"),
        ("Name three fruits and say how many you like to eat: 'I eat two apples a day.'", "Гурван жимсээ нэрлээд өдөрт хэд идэх дуртайгаа ярь: 'I eat two apples a day.'"),
    ]),
    "a1-this-that": ("This and that", "This ба that", [
        ("Hold an object near you. Say 'This is my ...'. Then point to an object far away: 'That is a ...'.", "Ойр байгаа зүйлээ барьж 'This is my ...' гэж хэл. Дараа нь холын зүйлийг заагаад 'That is a ...' гэж хэл."),
        ("Point to things near you and far from you: 'These are my shoes. Those are your shoes.'", "Ойр болон холын зүйлсээ заагаад ярь: 'These are my shoes. Those are your shoes.'"),
        ("You are in a shop. Ask: 'How much is this?' and 'How much are those?'", "Та дэлгүүрт байна. Асуу: 'How much is this?' ба 'How much are those?'"),
    ]),
    "a1-imperatives": ("Give instructions", "Заавар өгөх", [
        ("Tell a friend how to make a cup of tea. Use: first, then, next. 'First, boil the water.'", "Найздаа цай хэрхэн хийхийг хэл. first, then, next ашигла. 'First, boil the water.'"),
        ("Give three classroom rules. Use 'Don't': 'Don't be late.'", "Ангийн гурван дүрмийг хэл. 'Don't' ашигла: 'Don't be late.'"),
        ("Suggest three things to do this weekend with Let's: 'Let's go to the park.'", "Энэ амралтын өдөр хийх гурван зүйлийг Let's-ээр санал болго: 'Let's go to the park.'"),
    ]),
    "a1-possessives": ("My family and my things", "Миний гэр бүл, миний эд зүйлс", [
        ("Talk about your family. Use my: 'My mother is a teacher. My brother is ten.'", "Гэр бүлийнхээ тухай ярь. my ашигла: 'My mother is a teacher. My brother is ten.'"),
        ("Talk about a friend. Use his or her: 'Her name is Anna. His bag is blue.'", "Найзынхаа тухай ярь. his эсвэл her ашигла: 'Her name is Anna. His bag is blue.'"),
        ("Say who things belong to. Use 's: 'This is Tom's phone. That is my sister's coat.'", "Юу хэнийх болохыг хэл. 's ашигла: 'This is Tom's phone. That is my sister's coat.'"),
    ]),
    "a1-object-pronouns": ("People around me", "Миний эргэн тойрны хүмүүс", [
        ("Talk about a friend. Use him or her: 'I like her. I see her every day.'", "Найзынхаа тухай ярь. him эсвэл her ашигла: 'I like her. I see her every day.'"),
        ("Talk about you and your family. Use us and them: 'My parents love us. We help them.'", "Өөрийнхөө болон гэр бүлийнхээ тухай ярь. us ба them ашигла: 'My parents love us. We help them.'"),
        ("Someone asks you for help. Answer with me: 'Can you help me? Yes, I can help you.'", "Хэн нэгэн танаас тусламж гуйна. me ашиглаж хариул: 'Can you help me? Yes, I can help you.'"),
    ]),
    "a1-there-is-are": ("My room and my town", "Миний өрөө, миний хот", [
        ("Describe your bedroom. Use there is / there are: 'There is a bed. There are two windows.'", "Унтлагын өрөөгөө дүрсэл. there is / there are ашигла: 'There is a bed. There are two windows.'"),
        ("Describe your street or town: 'There is a market. There are many shops.'", "Гудамж эсвэл хотоо дүрсэл: 'There is a market. There are many shops.'"),
        ("Say what there isn't in your town: 'There isn't a beach. There aren't any trains.'", "Таны хотод юу байхгүйг хэл: 'There isn't a beach. There aren't any trains.'"),
    ]),
    "a1-have-got": ("What I have got", "Надад юу байдаг", [
        ("Say what you have got in your pocket or bag: 'I've got a phone and two keys.'", "Халаас эсвэл цүнхэндээ юу байгааг хэл: 'I've got a phone and two keys.'"),
        ("Describe a friend: 'She's got long black hair. He's got a big smile.'", "Найзаа дүрсэл: 'She's got long black hair. He's got a big smile.'"),
        ("Ask a partner three questions: 'Have you got a pet? Have you got a brother?' Then answer them.", "Хамтрагчаасаа гурван асуулт асуу: 'Have you got a pet? Have you got a brother?' Дараа нь өөрөө хариул."),
    ]),
    "a1-question-words": ("Ask me questions", "Надаас асуу", [
        ("You meet a new classmate. Ask three questions: What is your name? Where are you from? How old are you?", "Шинэ ангийнхантай танилцлаа. Гурван асуулт асуу: What is your name? Where are you from? How old are you?"),
        ("Ask about a person's day: What time do you get up? Who do you eat with? Why do you like it?", "Хүний өдрийн тухай асуу: What time do you get up? Who do you eat with? Why do you like it?"),
        ("Answer: Where do you live? Who is your best friend? When is your birthday?", "Хариул: Where do you live? Who is your best friend? When is your birthday?"),
    ]),
    "a1-adverbs-frequency": ("How often do you do it?", "Та үүнийг хэр олон хийдэг вэ?", [
        ("Say how often you do these: get up early, eat breakfast, walk to school. Use always, usually, sometimes, never.", "Эдгээрийг хэр олон хийдгээ хэл: эрт босох, өглөөний цай уух, сургууль руу алхах. always, usually, sometimes, never ашигла."),
        ("Talk about your weekend: 'I usually sleep late. I sometimes visit my grandmother.'", "Амралтын өдрийнхөө тухай ярь: 'I usually sleep late. I sometimes visit my grandmother.'"),
        ("Say three things you never do: 'I never eat fish. I never watch horror films.'", "Хэзээ ч хийдэггүй гурван зүйлээ хэл: 'I never eat fish. I never watch horror films.'"),
    ]),
    "a1-prepositions": ("Where is it?", "Энэ хаана байна вэ?", [
        ("Say where three things in your room are. Use in, on, under, next to: 'The lamp is on the table.'", "Өрөөндөө байгаа гурван зүйл хаана байгааг хэл. in, on, under, next to ашигла: 'The lamp is on the table.'"),
        ("Say your day with times: 'I get up at seven. I have lunch at one. I go to bed at ten.'", "Өдрөө цагтай нь хэл: 'I get up at seven. I have lunch at one. I go to bed at ten.'"),
        ("Give directions from your home to a shop: 'Go along the street. Walk past the school. It's opposite the bank.'", "Гэрээсээ дэлгүүр хүртэлх замыг хэл: 'Go along the street. Walk past the school. It's opposite the bank.'"),
    ]),
    "a1-can": ("What can you do?", "Та юу хийж чадах вэ?", [
        ("Say three things you can do and three things you can't do: 'I can swim. I can't drive.'", "Хийж чадах гурван зүйл, чадахгүй гурван зүйлээ хэл: 'I can swim. I can't drive.'"),
        ("Ask a partner: Can you cook? Can you play an instrument? Can you speak another language? Then answer.", "Хамтрагчаасаа асуу: Can you cook? Can you play an instrument? Can you speak another language? Дараа нь хариул."),
        ("Ask politely: 'Can I open the window? Can you help me, please?'", "Эелдгээр хүс: 'Can I open the window? Can you help me, please?'"),
    ]),
    "a1-like-want-would-like": ("Likes and wishes", "Дуртай зүйл, хүсэл", [
        ("Say three things you like doing: 'I like reading. I like cooking.'", "Хийх дуртай гурван зүйлээ хэл: 'I like reading. I like cooking.'"),
        ("Say what you want to do this year: 'I want to learn English. I want to travel.'", "Энэ жил юу хийхийг хүсэж буйгаа хэл: 'I want to learn English. I want to travel.'"),
        ("You are in a café. Order with would like: 'I'd like a tea, please. Would you like some cake?'", "Та кафед байна. would like ашиглаж захиал: 'I'd like a tea, please. Would you like some cake?'"),
    ]),
    "a1-simple-vs-continuous": ("Always and right now", "Байнга ба яг одоо", [
        ("Say what you usually do on Saturday. Then say what you are doing right now.", "Бямба гарагт юу хийдгээ хэл. Дараа нь яг одоо юу хийж байгаагаа хэл."),
        ("Describe your family: 'My father works in a bank. Today he is working at home.'", "Гэр бүлээ дүрсэл: 'My father works in a bank. Today he is working at home.'"),
        ("Look at a photo or the room around you. Say what people are doing and what they usually do.", "Зураг эсвэл эргэн тойрныхоо өрөөг хар. Хүмүүс юу хийж байгаа, ихэвчлэн юу хийдгийг хэл."),
    ]),
    "a1-countable-some-any": ("In my kitchen", "Миний гал тогоонд", [
        ("Say what is in your fridge. Use some: 'There is some milk. There are some eggs.'", "Хөргөгчид чинь юу байгааг хэл. some ашигла: 'There is some milk. There are some eggs.'"),
        ("Say what you don't have today. Use any: 'I haven't got any bread. There isn't any rice.'", "Өнөөдөр юу байхгүйг хэл. any ашигла: 'I haven't got any bread. There isn't any rice.'"),
        ("Ask a shop assistant: 'Have you got any apples? Is there any juice?'", "Худалдагчаас асуу: 'Have you got any apples? Is there any juice?'"),
    ]),
    "a1-was-were": ("Yesterday and last year", "Өчигдөр ба өнгөрсөн жил", [
        ("Say where you were yesterday at eight, at twelve and at six.", "Өчигдөр 8, 12, 6 цагт хаана байснаа хэл."),
        ("Talk about your last holiday: 'The weather was great. The hotel was small. The people were friendly.'", "Сүүлд амарсан амралтынхаа тухай ярь: 'The weather was great. The hotel was small. The people were friendly.'"),
        ("Ask a partner: Were you tired yesterday? Was it cold? Where were you last weekend? Then answer.", "Хамтрагчаасаа асуу: Were you tired yesterday? Was it cold? Where were you last weekend? Дараа нь хариул."),
    ]),
    "a1-past-simple": ("What did you do?", "Та юу хийсэн бэ?", [
        ("Tell me about yesterday. Use three verbs: 'I got up at seven. I went to work. I watched TV.'", "Өчигдөр юу хийснээ ярь. Гурван үйл үг ашигла: 'I got up at seven. I went to work. I watched TV.'"),
        ("Say three things you didn't do last weekend: 'I didn't clean my room.'", "Өнгөрсөн амралтаар хийгээгүй гурван зүйлээ хэл: 'I didn't clean my room.'"),
        ("Ask a partner: What did you eat for dinner? Where did you go? Did you enjoy it? Then answer.", "Хамтрагчаасаа асуу: What did you eat for dinner? Where did you go? Did you enjoy it? Дараа нь хариул."),
    ]),
    "a1-comparatives-superlatives": ("Which is better?", "Аль нь илүү вэ?", [
        ("Compare two cities, animals or foods: 'A horse is bigger than a dog.'", "Хоёр хот, амьтан эсвэл хоолыг харьцуул: 'A horse is bigger than a dog.'"),
        ("Say the best and the worst in your life: 'The best food is pizza. The worst day was Monday.'", "Амьдралдаа хамгийн сайн, хамгийн муу зүйлээ хэл: 'The best food is pizza. The worst day was Monday.'"),
        ("Compare yourself with a friend: 'He is taller than me. I am younger than him.'", "Өөрийгөө найзтайгаа харьцуул: 'He is taller than me. I am younger than him.'"),
    ]),
    "a1-going-to": ("My plans", "Миний төлөвлөгөө", [
        ("Say what you are going to do tonight and tomorrow.", "Өнөө орой болон маргааш юу хийх гэж байгаагаа хэл."),
        ("Talk about your plans for next summer: 'I'm going to visit the countryside. I'm not going to study.'", "Ирэх зуны төлөвлөгөөгөө ярь: 'I'm going to visit the countryside. I'm not going to study.'"),
        ("Ask a partner: What are you going to do after class? Are you going to cook? Then answer.", "Хамтрагчаасаа асуу: What are you going to do after class? Are you going to cook? Дараа нь хариул."),
    ]),
    "a1-ee-social": ("Meeting people", "Хүмүүстэй уулзах", [
        ("Meet someone new. Greet them, say your name and ask: 'Nice to meet you. How are you?'", "Шинэ хүнтэй уулз. Мэндэл, нэрээ хэлээд асуу: 'Nice to meet you. How are you?'"),
        ("Thank someone and say sorry: 'Thank you very much. Sorry I'm late.' Then answer 'You're welcome. No problem.'", "Талархаад уучлалт гуй: 'Thank you very much. Sorry I'm late.' Дараа нь 'You're welcome. No problem.' гэж хариул."),
        ("Say goodbye to a friend and make a plan: 'See you tomorrow. Have a nice weekend.'", "Найздаа баяртай гээд товл: 'See you tomorrow. Have a nice weekend.'"),
    ]),
    "a1-ee-time": ("What time is it?", "Хэдэн цаг болж байна вэ?", [
        ("Say the time now and then three other times: 'It's half past two. It's a quarter to six.'", "Одоогийн цагийг, дараа нь өөр гурван цагийг хэл: 'It's half past two. It's a quarter to six.'"),
        ("Say your daily times: 'I get up at ... My class starts at ... I finish at ...'", "Өдрийн цагаа хэл: 'I get up at ... My class starts at ... I finish at ...'"),
        ("Ask a stranger: 'Excuse me, what time is it? What time does the bus leave?' Then answer.", "Танихгүй хүнээс асуу: 'Excuse me, what time is it? What time does the bus leave?' Дараа нь хариул."),
    ]),
    "a1-ee-dates": ("Days, months and dates", "Гараг, сар, огноо", [
        ("Say today's date, the day of the week and the month.", "Өнөөдрийн огноо, гараг, сарыг хэл."),
        ("Say your birthday and two important dates: 'My birthday is on the fifth of May.'", "Төрсөн өдөр болон хоёр чухал өдрөө хэл: 'My birthday is on the fifth of May.'"),
        ("Ask a partner: When is your birthday? What day is your English class? Then answer.", "Хамтрагчаасаа асуу: When is your birthday? What day is your English class? Дараа нь хариул."),
    ]),
    "a1-ee-prices": ("How much is it?", "Хэд вэ?", [
        ("You are in a shop. Ask the price of three things: 'How much is this bag? How much are these shoes?'", "Та дэлгүүрт байна. Гурван зүйлийн үнийг асуу: 'How much is this bag? How much are these shoes?'"),
        ("Say three prices in dollars: 'The coffee is three dollars. The jacket is forty dollars.'", "Долларын үнэ гурвыг хэл: 'The coffee is three dollars. The jacket is forty dollars.'"),
        ("Pay for something: 'Here you are. Can I have a bag, please? Do you take cards?'", "Юм худалдан авч төлбөр төл: 'Here you are. Can I have a bag, please? Do you take cards?'"),
    ]),
    "a1-ee-requests": ("Polite requests", "Эелдэг хүсэлт", [
        ("Ask for help politely: 'Could you help me, please? Could you repeat that?'", "Эелдгээр тусламж гуй: 'Could you help me, please? Could you repeat that?'"),
        ("You are in a café. Ask for three things: 'Can I have a water, please? Could I see the menu?'", "Та кафед байна. Гурван зүйл хүс: 'Can I have a water, please? Could I see the menu?'"),
        ("Ask for permission: 'May I come in? Can I use your phone?' Then say yes or no politely.", "Зөвшөөрөл гуй: 'May I come in? Can I use your phone?' Дараа нь эелдгээр тийм эсвэл үгүй гэж хариул."),
    ]),
    # ---- A2 ----
    "a2-past-simple-questions": ("Questions about the past", "Өнгөрсөн тухай асуулт", [
        ("Ask a partner about their last holiday: Where did you go? Who did you go with? Did you like it? Then answer.", "Хамтрагчаасаа сүүлийн амралтынх нь тухай асуу: Where did you go? Who did you go with? Did you like it? Дараа нь хариул."),
        ("Say three things you didn't do last night and why: 'I didn't go out because it was cold.'", "Өнгөрсөн шөнө хийгээгүй гурван зүйлээ яагаад гэдгийг хамт хэл: 'I didn't go out because it was cold.'"),
        ("Tell a short story about a day at school or work. Ask yourself two questions and answer them.", "Сургууль эсвэл ажилд өнгөрүүлсэн нэг өдрийн тухай богино түүх ярь. Өөрөөсөө хоёр асуулт асууж хариул."),
    ]),
    "a2-adverbs-manner": ("How do you do it?", "Та үүнийг яаж хийдэг вэ?", [
        ("Say how you do things: 'I drive carefully. I speak English slowly. I work hard.'", "Юмыг яаж хийдгээ хэл: 'I drive carefully. I speak English slowly. I work hard.'"),
        ("Describe a friend with adverbs: 'She sings beautifully. He runs very fast.'", "Найзаа дайвар үгээр дүрсэл: 'She sings beautifully. He runs very fast.'"),
        ("Use really, quite and a bit: 'The film was really good. The test was quite difficult.'", "really, quite, a bit ашигла: 'The film was really good. The test was quite difficult.'"),
    ]),
    "a2-past-continuous": ("What was happening?", "Юу болж байсан бэ?", [
        ("Say what you were doing at eight o'clock last night.", "Өнгөрсөн орой 8 цагт юу хийж байсанаа хэл."),
        ("Describe a busy place yesterday: 'People were walking. Children were playing. A man was selling ice cream.'", "Өчигдөр хөл ихтэй байсан газрыг дүрсэл: 'People were walking. Children were playing. A man was selling ice cream.'"),
        ("Tell what was happening when something surprised you: 'I was walking home when it started to rain.'", "Таныг гайхшруулсан үед юу болж байсныг ярь: 'I was walking home when it started to rain.'"),
    ]),
    "a2-past-simple-vs-continuous": ("A story from the past", "Өнгөрсөн үеийн түүх", [
        ("Tell a story about a bad day. Use when and while: 'While I was cooking, the phone rang.'", "Муу өдрийн тухай түүх ярь. when ба while ашигла: 'While I was cooking, the phone rang.'"),
        ("Tell what happened to you on the way to school or work: 'I was waiting for the bus when I saw an old friend.'", "Сургууль эсвэл ажил руугаа явахдаа юу болсныг ярь: 'I was waiting for the bus when I saw an old friend.'"),
        ("Ask a partner: What were you doing when the lesson started? Then answer.", "Хамтрагчаасаа асуу: What were you doing when the lesson started? Дараа нь хариул."),
    ]),
    "a2-going-to": ("Future plans", "Ирээдүйн төлөвлөгөө", [
        ("Talk about your plans for next month: 'I'm going to start a new course.'", "Ирэх сарын төлөвлөгөөгөө ярь: 'I'm going to start a new course.'"),
        ("Look at the sky or the news and make a prediction: 'It's going to rain. The team is going to win.'", "Тэнгэр эсвэл мэдээг хараад таамаглал хэл: 'It's going to rain. The team is going to win.'"),
        ("Ask a partner about their dreams: What are you going to be? Where are you going to live? Then answer.", "Хамтрагчаасаа мөрөөдлийг нь асуу: What are you going to be? Where are you going to live? Дараа нь хариул."),
    ]),
    "a2-will-future": ("Promises and offers", "Амлалт ба санал", [
        ("Make three promises: 'I'll call you tonight. I won't be late.'", "Гурван амлалт өг: 'I'll call you tonight. I won't be late.'"),
        ("Offer to help: 'It's heavy. I'll carry it for you. I'll make some tea.'", "Туслахаа санал болго: 'It's heavy. I'll carry it for you. I'll make some tea.'"),
        ("Say what you think about the future: 'I think people will travel to Mars. I don't think cars will have drivers.'", "Ирээдүйн тухай бодлоо хэл: 'I think people will travel to Mars. I don't think cars will have drivers.'"),
    ]),
    "a2-present-continuous-future": ("Arrangements", "Товлосон төлөвлөгөө", [
        ("Say what you are doing tomorrow, on Saturday and next week. Give times: 'I'm meeting Anna at six.'", "Маргааш, бямба гаригт, ирэх долоо хоногт юу хийхээ хэл. Цагийг нь хэл: 'I'm meeting Anna at six.'"),
        ("Invite a friend: 'Are you doing anything on Friday? I'm going to the cinema. Would you like to come?'", "Найзаа урь: 'Are you doing anything on Friday? I'm going to the cinema. Would you like to come?'"),
        ("Say no politely: 'Sorry, I can't. I'm visiting my grandmother on Friday.'", "Эелдгээр татгалз: 'Sorry, I can't. I'm visiting my grandmother on Friday.'"),
    ]),
    "a2-as-as-too-enough": ("Too much or enough?", "Хэт их үү, хангалттай юу?", [
        ("Compare two things with as ... as: 'My phone is as expensive as yours. This bag isn't as heavy as that one.'", "as ... as-аар хоёр зүйлийг харьцуул: 'My phone is as expensive as yours. This bag isn't as heavy as that one.'"),
        ("Complain about a place: 'It's too hot. It's too noisy. There aren't enough chairs.'", "Нэг газрын талаар гомдол хэл: 'It's too hot. It's too noisy. There aren't enough chairs.'"),
        ("Say what you can't do and why: 'I'm too tired to go out. I'm not old enough to drive.'", "Юуг яагаад хийж чадахгүйгээ хэл: 'I'm too tired to go out. I'm not old enough to drive.'"),
    ]),
    "a2-quantifiers": ("How much and how many?", "Хэд, хэр их вэ?", [
        ("Ask and answer: How much water do you drink? How many friends have you got?", "Асуугаад хариул: How much water do you drink? How many friends have you got?"),
        ("Talk about your town: 'There are a lot of cafés. There is a little traffic. There are only a few parks.'", "Хотынхоо тухай ярь: 'There are a lot of cafés. There is a little traffic. There are only a few parks.'"),
        ("Talk about your free time: 'I have a little free time. I don't have many hobbies.'", "Чөлөөт цагийнхаа тухай ярь: 'I have a little free time. I don't have many hobbies.'"),
    ]),
    "a2-must-have-to": ("Rules and duties", "Дүрэм ба үүрэг", [
        ("Say three things you have to do every week: 'I have to clean my room.'", "Долоо хоног бүр заавал хийх гурван зүйлээ хэл: 'I have to clean my room.'"),
        ("Say three things you don't have to do: 'I don't have to get up early at the weekend.'", "Заавал хийх шаардлагагүй гурван зүйлээ хэл: 'I don't have to get up early at the weekend.'"),
        ("Give rules for a library or a road: 'You must be quiet. You mustn't run.'", "Номын сан эсвэл замын дүрмийг хэл: 'You must be quiet. You mustn't run.'"),
    ]),
    "a2-should": ("Give advice", "Зөвлөгөө өг", [
        ("A friend has a headache. Give three pieces of advice: 'You should rest. You shouldn't use your phone.'", "Найзын чинь толгой өвдөж байна. Гурван зөвлөгөө өг: 'You should rest. You shouldn't use your phone.'"),
        ("A friend wants to learn English fast. What should they do? Give advice.", "Найз чинь англи хэлийг хурдан сурахыг хүсэж байна. Юу хийх ёстой вэ? Зөвлөгөө өг."),
        ("Ask for advice: 'What should I do? Should I buy this phone?' Then answer.", "Зөвлөгөө асуу: 'What should I do? Should I buy this phone?' Дараа нь хариул."),
    ]),
    "a2-indefinite-possessive-pronouns": ("Something, someone, mine", "Something, someone, минийх", [
        ("Describe a room: 'There is something on the table. There is nobody here. Is anyone there?'", "Өрөөг дүрсэл: 'There is something on the table. There is nobody here. Is anyone there?'"),
        ("Say what is yours and what belongs to others: 'This is mine. That is hers. Those are theirs.'", "Юу чинийх, юу бусдынх болохыг хэл: 'This is mine. That is hers. Those are theirs.'"),
        ("Tell about a day when nothing went well: 'Nothing worked. Nobody helped me. I couldn't find anything.'", "Юу ч бүтээгүй өдрийн тухай ярь: 'Nothing worked. Nobody helped me. I couldn't find anything.'"),
    ]),
    "a2-defining-relative-clauses": ("Who, which, where", "Who, which, where", [
        ("Describe a person: 'My best friend is a person who always listens.'", "Хүнийг дүрсэл: 'My best friend is a person who always listens.'"),
        ("Explain what things are: 'A dictionary is a book which shows meanings. A café is a place where you drink coffee.'", "Юмсыг тайлбарла: 'A dictionary is a book which shows meanings. A café is a place where you drink coffee.'"),
        ("Describe a place you like: 'It is a park that has a big lake.'", "Таалагддаг газраа дүрсэл: 'It is a park that has a big lake.'"),
    ]),
    "a2-first-conditional": ("If this happens...", "Хэрэв ийм болбол...", [
        ("Say what you will do if the weather is good this weekend, and if it is bad.", "Энэ амралтын өдөр цаг агаар сайхан бол, муу бол юу хийхээ хэл."),
        ("Make three predictions: 'If I study hard, I will pass the exam.'", "Гурван таамаглал хэл: 'If I study hard, I will pass the exam.'"),
        ("Give a warning: 'If you don't wear a coat, you'll be cold. If you run, you'll fall.'", "Сануул: 'If you don't wear a coat, you'll be cold. If you run, you'll fall.'"),
    ]),
    "a2-present-perfect-experience": ("Have you ever...?", "Та хэзээ нэгэн цагт...?", [
        ("Say three things you have done in your life: 'I have been to Seoul. I have eaten sushi.'", "Амьдралдаа хийсэн гурван зүйлээ хэл: 'I have been to Seoul. I have eaten sushi.'"),
        ("Say three things you have never done: 'I have never flown. I have never seen snow.'", "Хэзээ ч хийж үзээгүй гурван зүйлээ хэл: 'I have never flown. I have never seen snow.'"),
        ("Ask a partner: Have you ever won a prize? Have you ever met a famous person? Then answer.", "Хамтрагчаасаа асуу: Have you ever won a prize? Have you ever met a famous person? Дараа нь хариул."),
    ]),
    "a2-present-perfect-for-since": ("How long?", "Хэр удаан?", [
        ("Say how long you have lived in your home, studied English and known your best friend. Use for and since.", "Гэртээ хэр удаан амьдарсан, англи хэл сурсан, хамгийн сайн найзаа хэр удаан мэддэгээ хэл. for ба since ашигла."),
        ("Say what you have just done, and what you have already done today.", "Дөнгөж сая юу хийснээ, өнөөдөр юуг аль хэдийн хийснээ хэл."),
        ("Say something you haven't done yet this week: 'I haven't called my aunt yet.'", "Энэ долоо хоногт хийж амжаагүй зүйлээ хэл: 'I haven't called my aunt yet.'"),
    ]),
    "a2-passives": ("How it is made", "Энэ хэрхэн хийгддэг вэ", [
        ("Explain how a product is made, such as tea, bread or paper: 'First the leaves are picked. Then they are dried.'", "Цай, талх, цаас зэрэг бүтээгдэхүүн хэрхэн хийгддэгийг тайлбарла: 'First the leaves are picked. Then they are dried.'"),
        ("Talk about a famous place or building: 'It was built in 1900. It is visited by many tourists.'", "Алдартай газар эсвэл барилгын тухай ярь: 'It was built in 1900. It is visited by many tourists.'"),
        ("Say where things are made or spoken: 'English is spoken in many countries. Cars are made in Japan.'", "Юм хаана үйлдвэрлэгддэг, ямар хэлээр ярьдгийг хэл: 'English is spoken in many countries. Cars are made in Japan.'"),
    ]),
    "a2-past-perfect": ("What had already happened?", "Юу аль хэдийн болчихсон байсан бэ?", [
        ("Tell about arriving late: 'When I got to the station, the train had already left.'", "Хоцорч ирсэн тухайгаа ярь: 'When I got to the station, the train had already left.'"),
        ("Say what you had done before you went to bed last night: 'I had finished my homework before I went to bed.'", "Өчигдөр орой унтахаасаа өмнө юу хийчихсэн байснаа хэл: 'I had finished my homework before I went to bed.'"),
        ("Tell a short story about a surprise. Say what had happened before it.", "Гэнэтийн зүйлийн тухай богино түүх ярь. Түүнээс өмнө юу болчихсон байсныг хэл."),
    ]),
    "a2-verb-patterns": ("Enjoy, decide, want", "Enjoy, decide, want", [
        ("Say what you enjoy, hate and don't mind doing: 'I enjoy cooking. I hate waiting.'", "Юу хийх таалагддаг, үзэн яддаг, огт хамаагүй байдгаа хэл: 'I enjoy cooking. I hate waiting.'"),
        ("Say what you decided, hope and want to do this year: 'I decided to learn English. I hope to travel.'", "Энэ жил юу хийхээр шийдсэн, найдаж, хүсэж буйгаа хэл: 'I decided to learn English. I hope to travel.'"),
        ("Tell a friend what you stopped doing and what you started doing: 'I stopped eating sugar. I started to run.'", "Юуг хийхээ больсон, юуг эхэлснээ ярь: 'I stopped eating sugar. I started to run.'"),
    ]),
    "a2-second-conditional": ("If I were...", "Хэрэв би...", [
        ("Say what you would do if you won a lot of money.", "Их мөнгө хожвол юу хийхээ хэл."),
        ("Say what you would do if you could live anywhere: 'If I lived by the sea, I would swim every day.'", "Хаана ч амьдрах боломжтой бол юу хийхээ хэл: 'If I lived by the sea, I would swim every day.'"),
        ("Give advice with 'If I were you': 'If I were you, I would talk to her.' Give two examples.", "'If I were you'-ээр зөвлөгөө өг: 'If I were you, I would talk to her.' Хоёр жишээ хэл."),
    ]),
}
