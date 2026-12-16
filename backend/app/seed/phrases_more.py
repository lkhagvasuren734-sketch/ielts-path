"""Practical English: fifteen more everyday situations (own text). One line per sentence: voice|English|Mongolian.
Voice a = visitor / customer / child, voice b = the other person, so a question and its answer have different voices."""


def _t(slug, title, title_mn, scene, raw):
    sentences = []
    for line in raw.strip().splitlines():
        v, en, mn = [x.strip() for x in line.split("|")]
        sentences.append((en, mn, v))
    return dict(slug=slug, title=title, title_mn=title_mn, scene=scene, sentences=sentences)


MORE = [
    _t("kids", "Talking with your child", "Хүүхэдтэйгээ ярих", "kids", """
b|Good morning, sweetheart. Time to wake up.|Өглөөний мэнд, хайрт минь. Босох цаг боллоо.
a|Five more minutes, please.|Дахиад тав минут, гуйя.
b|No, you will be late for school. Get up now.|Үгүй, чи сургуульдаа хоцорно. Одоо босоорой.
b|Brush your teeth and wash your face.|Шүдээ угаагаад нүүрээ угаа.
a|Can I wear my blue jumper today?|Би өнөөдөр цэнхэр цамцаа өмсөж болох уу?
b|Yes, but put on your coat. It's cold outside.|Болно, гэхдээ пальтогоо өмс. Гадаа хүйтэн байна.
b|What would you like for breakfast?|Өглөөний цайндаа юу идмээр байна?
a|I want porridge and some milk, please.|Би будаатай сүү авмаар байна.
b|Eat slowly and finish your milk.|Удаан идээд сүүгээ дуусга.
b|Have you packed your school bag?|Сургуулийн цүнхээ бэлдсэн үү?
a|Yes, but I can't find my pencil case.|Тийм, гэвч харандааны хайрцгаа олохгүй байна.
b|It's on the table next to the door.|Хаалганы хажуу дахь ширээн дээр байна.
b|Hold my hand when we cross the road.|Зам гарахдаа миний гараас атга.
a|Mum, can you help me with my homework?|Ээж ээ, надад гэрийн даалгавраа хийхэд тусалж чадах уу?
b|Of course. Let's do it together after dinner.|Мэдээж. Оройн хоолны дараа хамт хийцгээе.
b|Please put your toys away before dinner.|Оройн хоолны өмнө тоглоомоо цэгцлээрэй.
a|Can I watch cartoons for a little while?|Би бага зэрэг хүүхэлдэйн кино үзэж болох уу?
b|Only for half an hour, then it's bath time.|Зөвхөн хагас цаг, дараа нь усанд орох цаг.
b|Well done! I'm very proud of you.|Сайн байна! Би чамаар маш их бахархаж байна.
a|I'm sorry I was rude. I won't do it again.|Би бүдүүлэг аашилсандаа уучлаарай. Дахиж ингэхгүй.
b|It's all right. Thank you for saying sorry.|Зүгээр. Уучлалт гуйсанд баярлалаа.
b|It's time for bed. Shall I read you a story?|Унтах цаг боллоо. Би чамд үлгэр уншиж өгөх үү?
a|Yes, please. Can you leave the light on?|Тийм ээ. Гэрлийг асаалттай үлдээж болох уу?
b|Sweet dreams. I love you.|Сайхан зүүд зүүдэлээрэй. Би чамд хайртай.
"""),
    _t("doctor", "At the doctor", "Эмч дээр", "doctor", """
a|Hello, I have an appointment at ten o'clock.|Сайн байна уу, надад арван цагт цаг товлосон байгаа.
b|Please take a seat. The doctor will see you soon.|Суугаарай. Эмч удахгүй таныг хүлээн авна.
b|What seems to be the problem?|Юу нь зовоож байна вэ?
a|I have a bad headache and a sore throat.|Миний толгой маш их өвдөж, хоолой минь хорсож байна.
b|How long have you had these symptoms?|Эдгээр шинж тэмдэг хэд хоног байна вэ?
a|Since Monday. I also have a fever.|Даваа гарагаас хойш. Бас халуурч байна.
b|Let me take your temperature.|Би таны биеийн халууныг хэмжье.
b|Please open your mouth and say "ah".|Амаа ангайгаад "аа" гэж хэлээрэй.
b|Do you have any allergies?|Танд харшил байдаг уу?
a|Yes, I'm allergic to penicillin.|Тийм, би пенициллинд харшилтай.
b|Are you taking any other medicine?|Та өөр эм ууж байгаа юу?
a|No, I'm not taking anything at the moment.|Үгүй, одоогоор юу ч уугаагүй байна.
b|I'm going to listen to your chest. Breathe in deeply.|Би таны цээжийг сонсъё. Гүнзгий амьсгаа аваарай.
a|Is it something serious, doctor?|Энэ нь ноцтой юм уу, эмч ээ?
b|No, it's just a throat infection.|Үгүй, зүгээр л хоолойн халдвар.
b|I'll write you a prescription for some antibiotics.|Би танд антибиотикийн жор бичиж өгье.
b|Take one tablet three times a day after meals.|Өдөрт гурван удаа хоолны дараа нэг үрэл уугаарай.
a|Should I stay at home and rest?|Би гэртээ байж амрах уу?
b|Yes, rest for three days and drink plenty of water.|Тийм, гурван өдөр амраад их ус уугаарай.
a|Do I need to come back for another check-up?|Дахин үзүүлэхээр ирэх шаардлагатай юу?
b|Come back in a week if you don't feel better.|Долоо хоногийн дараа сайжрахгүй бол дахин ирээрэй.
a|Thank you, doctor. I feel better already.|Баярлалаа, эмч ээ. Би аль хэдийн дээрдсэн мэт байна.
"""),
    _t("pharmacy", "At the pharmacy", "Эмийн санд", "pharmacy", """
a|Good afternoon. Do you have anything for a cold?|Өдрийн мэнд. Ханиадад ямар нэг эм байна уу?
b|Yes. Do you have a cough or a runny nose?|Тийм. Ханиалгатай юу, хамар гоожиж байна уу?
a|Both. And I have a little fever as well.|Хоёулаа. Бас бага зэрэг халуурч байна.
b|I recommend these tablets. They help with all of that.|Би эдгээр үрлийг зөвлөе. Энэ бүгдэд тусална.
a|How often should I take them?|Хэдэн цаг тутамд уух вэ?
b|Take two tablets every six hours.|Зургаан цаг тутамд хоёр үрэл уугаарай.
a|Are there any side effects?|Гаж нөлөө байдаг уу?
b|They can make you feel sleepy, so don't drive.|Нойрмоглуулж болох тул машин битгий жолоодоорой.
a|Here is my prescription from the doctor.|Энэ эмчийн бичсэн миний жор.
b|Just a moment. I'll get it ready for you.|Түр хүлээгээрэй. Би бэлдэж өгье.
b|Do you have any allergies I should know about?|Миний мэдэх ёстой харшил танд байна уу?
a|Yes, I'm allergic to aspirin.|Тийм, би аспиринд харшилтай.
b|Then this medicine is safe for you.|Тэгвэл энэ эм танд аюулгүй.
a|Can I have something for a headache?|Толгойн өвдөлтөнд ямар нэг юм авч болох уу?
b|These painkillers work well. Take one with water.|Эдгээр өвдөлт намдаагч сайн үйлчилдэг. Усаар нэгийг уугаарай.
a|Do you sell plasters and bandages?|Наалт болон боолт зардаг уу?
b|Yes, they are on the shelf behind you.|Тийм, таны ард тавиур дээр байна.
a|How much is it altogether?|Нийт хэд болох вэ?
b|That's fifteen thousand tugrik.|Арван таван мянган төгрөг.
a|Do I need to take this with food?|Үүнийг хоолтой уух ёстой юу?
b|Yes, take it after you eat, not on an empty stomach.|Тийм, хоолны дараа уугаарай, хоосон өлөн хэвлийд биш.
b|If you don't feel better in three days, see a doctor.|Гурван өдрийн дараа дээрдэхгүй бол эмчид үзүүлээрэй.
a|Thank you for your help.|Тусалсанд баярлалаа.
"""),
    _t("bank", "At the bank", "Банкинд", "bank", """
a|Hello, I would like to open a bank account.|Сайн байна уу, би дансаа нээлгэхийг хүсч байна.
b|Certainly. Do you have your passport with you?|Мэдээж. Паспорт тань байгаа юу?
a|Yes, and a proof of address as well.|Тийм, бас оршин суугаа хаягийн баталгаа байгаа.
b|Would you like a current account or a savings account?|Харилцах данс уу, хадгаламжийн данс уу?
a|A current account, please.|Харилцах данс авъя.
b|Please fill in this form and sign at the bottom.|Энэ маягтыг бөглөж доор нь гарын үсгээ зураарай.
a|Is there a monthly fee for the account?|Дансны сарын хураамж бий юу?
b|No, there are no monthly fees for students.|Үгүй, оюутнуудад сарын хураамж байхгүй.
a|How long will it take to get my card?|Картаа хэдэн хоногт авах вэ?
b|It will arrive by post within five working days.|Ажлын таван өдрийн дотор шуудангаар ирнэ.
a|I'd like to deposit five hundred thousand tugrik.|Би таван зуун мянган төгрөг хийлгэмээр байна.
b|Please fill in this deposit slip.|Энэ орлогын хуудсыг бөглөөрэй.
a|I want to withdraw some cash, please.|Би бэлэн мөнгө авмаар байна.
b|How much would you like to withdraw?|Хэдийг авах вэ?
a|Could you tell me my account balance?|Миний дансны үлдэгдлийг хэлж өгөх үү?
b|Your balance is two million three hundred thousand.|Таны үлдэгдэл хоёр сая гурван зуун мянган төгрөг байна.
a|I'd like to transfer money abroad. What is the fee?|Би гадаад руу мөнгө шилжүүлэх гэсэн юм. Хураамж нь хэд вэ?
b|The fee is ten thousand tugrik per transfer.|Шилжүүлэг бүрийн хураамж арван мянган төгрөг.
a|I've lost my bank card. What should I do?|Би банкны картаа гээчихлээ. Яах ёстой вэ?
b|We will block it now and order you a new one.|Бид одоо хаагаад танд шинийг захиална.
a|How do I set up online banking?|Интернет банкийг яаж тохируулах вэ?
b|Download our app and I'll help you log in.|Манай аппыг татаад нэвтрэхэд тань тусалъя.
a|Thank you. Have a nice day.|Баярлалаа. Өдрийг сайхан өнгөрүүлээрэй.
"""),
    _t("directions", "Asking for directions", "Зам асуух", "directions", """
a|Excuse me, could you help me? I'm lost.|Уучлаарай, надад туслах уу? Би төөрчихлөө.
b|Of course. Where do you want to go?|Мэдээж. Та хаашаа явмаар байна?
a|How do I get to the central station?|Төв буудал руу яаж очих вэ?
b|Go straight on and take the second left.|Шулуун яваад хоёр дахь замаар зүүн тийш эргээрэй.
a|Is it far from here?|Эндээс хол уу?
b|No, it's about ten minutes on foot.|Үгүй, явганаар арав орчим минут.
a|Could you show me on the map, please?|Газрын зураг дээр заагаад өгөх үү?
b|Sure. We are here, and the station is there.|Мэдээж. Бид энд байна, буудал тэнд байна.
b|Turn right at the traffic lights.|Гэрлэн дохион дээр баруун тийш эргээрэй.
b|Cross the bridge and you will see a big bank.|Гүүрээр гараад том банк харагдана.
a|Is there a pharmacy near here?|Энэ ойр эмийн сан байна уу?
b|Yes, it's opposite the post office.|Тийм, шуудангийн эсрэг талд байна.
a|Can I walk there, or should I take a bus?|Би тийшээ алхаж болох уу, автобусаар явах уу?
b|You can walk. It's only five minutes from here.|Алхаж болно. Эндээс ердөө таван минут.
a|Which bus goes to the airport?|Аль автобус онгоцны буудал руу явдаг вэ?
b|Take bus number twenty-three from that stop.|Тэр буудлаас хорин гуравдугаар автобусанд суугаарай.
a|Sorry, I didn't catch that. Could you repeat it?|Уучлаарай, би сайн сонссонгүй. Давтаж хэлэх үү?
b|Go straight, turn left, and it's on your right.|Шулуун яваад, зүүн тийш эргэхэд баруун талд байна.
a|Is this the right way to the museum?|Музей рүү явах зам энэ мөн үү?
b|No, you went the wrong way. Go back to the corner.|Үгүй, та буруу явжээ. Буланд буцаж очоорой.
a|Is it next to the park?|Энэ нь цэцэрлэгт хүрээлэнгийн хажууд уу?
b|Yes, you can't miss it.|Тийм, алдахгүй шүү.
a|Thank you very much. You've been very kind.|Маш их баярлалаа. Та маш эелдэг байна.
"""),
    _t("phone", "Phone calls", "Утсаар ярих", "phone", """
b|Good morning, Bright Dental Clinic. How can I help you?|Өглөөний мэнд, Брайт шүдний эмнэлэг. Би танд юугаар туслах вэ?
a|Hello, I'd like to make an appointment, please.|Сайн байна уу, би цаг авмаар байна.
b|Certainly. What day would suit you?|Мэдээж. Танд ямар өдөр тохиромжтой вэ?
a|Do you have anything free on Thursday?|Пүрэв гарагт сул цаг байна уу?
b|Let me check. We have a space at three o'clock.|Би шалгая. Гурван цагт сул цаг байна.
a|That's perfect. Could you put me down for that?|Яг тохиромжтой. Намайг тэр цагт бүртгээрэй.
b|May I have your name and phone number?|Таны нэр, утасны дугаарыг авч болох уу?
a|My name is Bat, and my number is 9911 2233.|Миний нэр Бат, дугаар 9911 2233.
a|Could I speak to Mr Brown, please?|Ноён Брауныг дуудаж өгөх үү?
b|I'm afraid he is in a meeting at the moment.|Харамсалтай нь тэр одоо хурал дээр байна.
b|Would you like to leave a message?|Захиас үлдээх үү?
a|Yes, please ask him to call me back.|Тийм, надруу эргэж залгахыг хэлээрэй.
b|Sorry, I can't hear you very well. The line is bad.|Уучлаарай, би таныг сайн сонсохгүй байна. Шугам муу байна.
a|Could you speak a little more slowly, please?|Бага зэрэг удаан ярих уу?
a|Sorry, I think you have the wrong number.|Уучлаарай, та буруу дугаар руу залгасан байх.
b|Oh, I'm sorry to bother you.|Өө, төвөг удсанд уучлаарай.
a|I'm calling about the job advertisement.|Би ажлын зарын талаар залгаж байна.
b|Please hold on. I'll put you through.|Түр хүлээгээрэй. Би таныг холбож өгье.
a|Can I change my appointment to Friday?|Цагаа баасан гараг руу шилжүүлж болох уу?
b|Of course. Friday at two o'clock is free.|Мэдээж. Баасан гарагийн хоёр цаг сул байна.
a|Thank you. I'll see you then. Goodbye.|Баярлалаа. Тэгвэл тэр үед уулзъя. Баяртай.
b|Thank you for calling. Have a nice day.|Залгасанд баярлалаа. Өдрийг сайхан өнгөрүүлээрэй.
"""),
    _t("interview", "Job interview", "Ажлын ярилцлага", "interview", """
b|Good morning. Please come in and take a seat.|Өглөөний мэнд. Орж ирээд суугаарай.
a|Good morning. Thank you for seeing me today.|Өглөөний мэнд. Өнөөдөр намайг хүлээн авсанд баярлалаа.
b|Could you tell me a little about yourself?|Өөрийнхөө тухай товч танилцуулах уу?
a|I graduated last year and I have two years of experience.|Би өнгөрсөн жил төгссөн, хоёр жилийн туршлагатай.
b|Why do you want to work for our company?|Та яагаад манай компанид ажиллахыг хүсч байна вэ?
a|Because your company is growing and I want to learn.|Учир нь танай компани өсөн хөгжиж байгаа, би суралцахыг хүсэж байна.
b|What are your greatest strengths?|Таны хамгийн хүчтэй талууд юу вэ?
a|I'm hard-working, organised and a good team player.|Би хөдөлмөрч, цэгцтэй, багаар сайн ажилладаг.
b|And what would you say is your weakness?|Сул тал чинь юу гэж та хэлэх вэ?
a|Sometimes I spend too long making things perfect.|Заримдаа би бүх зүйлийг төгс болгохоор хэт удаан ажилладаг.
b|Can you give me an example of a difficult situation at work?|Ажил дээр хэцүү нөхцөл байдлын жишээ хэлж өгөх үү?
a|Once we had a tight deadline, so I planned our tasks carefully.|Нэг удаа хугацаа маш богино байсан тул би ажлаа сайтар төлөвлөсөн.
b|How do you deal with stress?|Стресстэй хэрхэн тэмцдэг вэ?
a|I make a list and take short breaks to stay calm.|Би жагсаалт гаргаж, богино завсарлага аваад тайван байдаг.
b|Where do you see yourself in five years?|Таван жилийн дараа өөрийгөө хаана харж байна вэ?
a|I hope to be a senior member of the team.|Би багийн ахлах гишүүн болсон байхыг хүсэж байна.
b|When would you be able to start?|Хэзээ ажилдаа орж чадах вэ?
a|I can start in two weeks' time.|Би хоёр долоо хоногийн дараа эхэлж чадна.
a|May I ask about the working hours and the salary?|Ажлын цаг болон цалингийн талаар асууж болох уу?
b|You would work from nine to six, Monday to Friday.|Та Даваагаас Баасан хүртэл есөөс зургаа хүртэл ажиллана.
b|Do you have any questions for us?|Танд бидэнд асуух зүйл бий юу?
a|Thank you for your time. I look forward to hearing from you.|Цаг гаргасанд баярлалаа. Таны хариуг хүлээж байна.
"""),
    _t("supermarket", "At the supermarket", "Супермаркетад", "supermarket", """
a|Excuse me, where can I find the rice?|Уучлаарай, будаа хаанаас олох вэ?
b|It's in aisle three, next to the pasta.|Гуравдугаар эгнээнд, гоймонгийн хажууд байна.
a|Do you have fresh bread today?|Өнөөдөр шинэхэн талх байна уу?
b|Yes, the bakery section is at the back.|Тийм, талхны хэсэг хойд талд байна.
a|How much are these apples per kilo?|Эдгээр алим кило нь хэд вэ?
b|They are four thousand tugrik a kilo.|Кило нь дөрвөн мянган төгрөг.
a|I'd like half a kilo of tomatoes, please.|Хагас кило улаан лооль өгөөч.
b|Here you are. Anything else?|Энэ байна. Өөр юу авах вэ?
a|Where are the frozen vegetables?|Хөлдөөсөн ногоо хаана байна вэ?
b|They are in the freezers by the wall.|Хананы дагуух хөргөгчинд байна.
a|Is this milk still fresh? Let me check the date.|Энэ сүү шинэхэн үү? Хугацааг нь харъя.
b|The expiry date is next Friday.|Дуусах хугацаа нь ирэх баасан гараг.
a|Do you have a basket or a trolley?|Сагс эсвэл тэрэг байна уу?
b|Baskets are by the entrance.|Сагсууд үүдний дэргэд байна.
a|Is this on special offer this week?|Энэ долоо хоногт хямдралтай юу?
b|Yes, buy one and get the second half price.|Тийм, нэгийг авбал хоёр дахийг хагас үнээр авна.
b|Do you have a loyalty card?|Танд хөнгөлөлтийн карт байна уу?
a|No, I don't. Can I get one today?|Үгүй, байхгүй. Өнөөдөр авч болох уу?
b|Yes, please fill in this short form.|Тийм, энэ богино маягтыг бөглөөрэй.
a|Can I pay by card?|Картаар төлж болох уу?
b|Of course. Please put your card in the machine.|Мэдээж. Картаа төхөөрөмжид хийнэ үү.
b|Would you like a bag for five hundred tugrik?|Таван зуун төгрөгийн уут авах уу?
a|Yes, please. Could you pack the eggs carefully?|Тийм. Өндөгийг болгоомжтой хийж өгөх үү?
b|Here is your receipt. Thank you for shopping with us.|Энэ таны баримт. Манайд худалдан авалт хийсэнд баярлалаа.
"""),
    _t("smalltalk", "Small talk", "Танилцах, ярилцаж эхлэх", "smalltalk", """
a|Hi, I'm Anna. Nice to meet you.|Сайн уу, би Анна. Танилцсандаа таатай байна.
b|Nice to meet you too. I'm David.|Танилцсандаа таатай байна. Би Дэвид.
b|Where are you from?|Та хаанаас ирсэн бэ?
a|I'm from Mongolia. I come from Ulaanbaatar.|Би Монголоос ирсэн. Улаанбаатараас.
b|Oh, that's interesting. How long have you been here?|Өө, сонирхолтой юм. Та энд хэр удаж байна?
a|Only two months. I'm still getting used to it.|Ердөө хоёр сар. Би одоо л дасаж байна.
b|What do you do?|Та юу хийдэг вэ?
a|I'm a student. I study business at the university.|Би оюутан. Их сургуульд бизнесийн чиглэлээр сурдаг.
a|And what about you? Do you work near here?|Харин та? Та энэ ойр ажилладаг уу?
b|Yes, I work in an office just down the street.|Тийм, би яг энэ гудамжны төгсгөлд оффист ажилладаг.
a|Do you like living in this city?|Та энэ хотод амьдрах дуртай юу?
b|I love it. There's always something to do.|Би их дуртай. Үргэлж хийх зүйл олддог.
b|What do you like to do in your free time?|Чөлөөт цагаараа юу хийх дуртай вэ?
a|I like reading, cooking and going for walks.|Би ном унших, хоол хийх, зугаалах дуртай.
a|The weather is lovely today, isn't it?|Өнөөдөр цаг агаар сайхан байна, тийм биш юу?
b|Yes, it's much warmer than yesterday.|Тийм, өчигдрөөс хамаагүй дулаахан байна.
b|Would you like to have a coffee with me sometime?|Хэзээ нэг өдөр надтай кофе уух уу?
a|I'd love to. That sounds great.|Таатай байна. Сайхан санаа байна.
a|Could I have your phone number?|Таны утасны дугаарыг авч болох уу?
b|Sure. Let's keep in touch.|Мэдээж. Холбоотой байцгаая.
a|It was lovely talking to you. See you soon!|Тантай ярилцахад таатай байлаа. Удахгүй уулзъя!
b|You too. Take care!|Таны ч мөн адил. Өөрийгөө хайрла!
"""),
    _t("apartment", "Renting an apartment", "Байр түрээслэх", "apartment", """
a|Hello, I'm calling about the flat to rent.|Сайн байна уу, би түрээсийн байрны талаар залгаж байна.
b|Yes, it's still available. Would you like to see it?|Тийм, чөлөөтэй байгаа. Үзэхийг хүсэж байна уу?
a|Yes, can I come tomorrow afternoon?|Тийм, маргааш үдээс хойш очиж болох уу?
b|Of course. Let me give you the address.|Мэдээж. Хаягийг хэлье.
a|How many bedrooms does it have?|Хэдэн унтлагын өрөөтэй вэ?
b|It has two bedrooms, a kitchen and a bathroom.|Хоёр унтлагын өрөө, гал тогоо, угаалгын өрөөтэй.
a|How much is the rent per month?|Сарын түрээс хэд вэ?
b|It's eight hundred thousand tugrik a month.|Сард найман зуун мянган төгрөг.
a|Are the bills included in the price?|Төлбөрүүд үнэд багтсан уу?
b|No, electricity and internet are extra.|Үгүй, цахилгаан болон интернет тусдаа.
a|Is the flat furnished?|Байр тавилгатай юу?
b|Yes, it comes with a bed, a sofa and a washing machine.|Тийм, ортой, буйдантай, угаалгын машинтай.
a|Which floor is it on, and is there a lift?|Хэддүгээр давхарт вэ, цахилгаан шат бий юу?
b|It's on the fourth floor and there is a lift.|Дөрөвдүгээр давхарт, цахилгаан шат бий.
a|Is it close to public transport?|Нийтийн тээвэрт ойрхон уу?
b|Yes, the bus stop is just two minutes away.|Тийм, автобусны буудал хоёрхон минутын зайтай.
a|How much is the deposit?|Барьцаа хэд вэ?
b|It's one month's rent, which you get back when you leave.|Нэг сарын түрээс, гарахад тань буцааж өгнө.
a|How long is the contract?|Гэрээ хэр удаан хугацаатай вэ?
b|The contract is for twelve months.|Гэрээ арван хоёр сарын хугацаатай.
a|Can I have pets in the flat?|Байранд гэрийн тэжээвэр амьтан тэжээж болох уу?
b|Small pets are fine, but please ask first.|Жижиг амьтан болно, гэхдээ эхлээд асууна уу.
a|I'll take it. When can I move in?|Би үүнийг авъя. Хэзээ нүүж орж болох вэ?
b|You can move in on the first of next month.|Та ирэх сарын нэгнээс нүүж орж болно.
"""),
    _t("post", "At the post office", "Шуудан дээр", "post", """
a|Hello, I'd like to send this parcel to London.|Сайн байна уу, би энэ илгээмжийг Лондон руу явуулах гэсэн юм.
b|Please put it on the scale. Let me weigh it.|Жин дээр тавиарай. Би жинлэе.
b|It weighs two kilos. Is there anything fragile inside?|Хоёр кило жинтэй байна. Дотор нь эвдрэх зүйл бий юу?
a|Yes, there are some glasses. Please be careful.|Тийм, шилэн аяга байгаа. Болгоомжтой байгаарай.
a|How much does it cost to send by air mail?|Агаарын шуудангаар явуулахад хэдэн төгрөг вэ?
b|It costs forty thousand tugrik.|Дөчин мянган төгрөг.
a|How long will it take to arrive?|Хэр удаан хугацаанд очих вэ?
b|About seven to ten working days.|Ажлын долоогоос арван өдөр орчим.
a|Is there a faster way to send it?|Илүү хурдан явуулах арга бий юу?
b|Yes, express delivery takes three days, but it costs more.|Тийм, шуурхай хүргэлт гурван өдөр, гэхдээ илүү үнэтэй.
a|Could I have a tracking number, please?|Мөрдөх дугаар авч болох уу?
b|Of course. It's on your receipt.|Мэдээж. Таны баримт дээр байгаа.
a|I'd like three stamps for letters to Japan.|Япон руу илгээх захидлын гурван марк авъя.
b|Here you are. That's six thousand tugrik.|Энэ байна. Зургаан мянган төгрөг.
a|Where can I post this letter?|Энэ захидлыг хаана шуудангаар илгээх вэ?
b|The red postbox is outside, by the door.|Улаан шуудангийн хайрцаг гадаа, хаалганы дэргэд байна.
a|I'm waiting for a parcel. Has it arrived?|Би илгээмж хүлээж байна. Ирсэн үү?
b|May I see your ID and the collection slip?|Таны үнэмлэх болон авах хуудсыг үзэж болох уу?
a|Can you give me the sender's address on this form?|Энэ маягт дээр илгээгчийн хаягийг бичиж өгөх үү?
b|Please write the address clearly in capital letters.|Хаягийг том үсгээр тод бичээрэй.
a|Can I send money from here as well?|Эндээс мөнгө ч шилжүүлж болох уу?
b|Yes, but you need to fill in another form.|Тийм, гэхдээ өөр маягт бөглөх хэрэгтэй.
a|Thank you. That's all I need.|Баярлалаа. Надад ердөө л энэ хэрэгтэй байсан.
"""),
    _t("gym", "At the gym", "Фитнесс заалд", "gym", """
a|Hello, I'd like to join the gym.|Сайн байна уу, би фитнесс заалд элсэхийг хүсч байна.
b|Welcome. Would you like a monthly or a yearly membership?|Тавтай морил. Сарын эсвэл жилийн гишүүнчлэл авах уу?
a|How much is the monthly membership?|Сарын гишүүнчлэл хэд вэ?
b|It's one hundred thousand tugrik a month.|Сард нэг зуун мянган төгрөг.
a|What time does the gym open and close?|Заал хэдэн цагт нээгдэж, хэдэн цагт хаагддаг вэ?
b|We are open from six in the morning until ten at night.|Бид өглөөний зургаагаас шөнийн арав хүртэл ажилладаг.
a|Can I have a tour of the gym?|Заалаар зочилж үзэж болох уу?
b|Sure. This is the weights area, and cardio is upstairs.|Мэдээж. Энэ жинлүүрийн хэсэг, кардио дээд давхарт байна.
a|Do you offer any group classes?|Бүлгийн хичээл байдаг уу?
b|Yes, we have yoga, spinning and aerobics.|Тийм, йог, спиннинг, аэробик байдаг.
a|I'm a beginner. Could you show me how to use this machine?|Би эхлэн суралцагч. Энэ төхөөрөмжийг яаж ашиглахыг үзүүлэх үү?
b|Of course. Sit down and adjust the seat first.|Мэдээж. Эхлээд суугаад суудлаа тохируул.
b|Keep your back straight and breathe out as you push.|Нуруугаа тэгш барьж, түлхэхдээ амьсгалаа гарга.
a|How many times should I repeat it?|Хэдэн удаа давтах ёстой вэ?
b|Do three sets of twelve repetitions.|Арван хоёр давталтаар гурван сет хий.
a|I need a short break. I'm out of breath.|Надад богино завсарлага хэрэгтэй байна. Би амьсгаадаж байна.
b|Take your time and drink some water.|Яарах хэрэггүй, ус ууж аваарай.
a|Where are the changing rooms and the lockers?|Хувцас солих өрөө болон шүүгээ хаана байна вэ?
b|They are down the corridor, on your left.|Коридороор явахад зүүн талд байна.
a|Do I need to bring my own towel?|Би өөрийн алчуураа авчрах ёстой юу?
b|Yes, but you can borrow one for a small fee.|Тийм, гэхдээ бага хураамжаар түрээслэж болно.
a|Could you make a training plan for me?|Надад дасгалын хөтөлбөр гаргаж өгөх үү?
b|Yes, our trainer will meet you on Monday.|Тийм, манай дасгалжуулагч Даваа гарагт тантай уулзана.
"""),
    _t("emergency", "Emergencies", "Яаралтай тусламж", "emergency", """
a|Help! Please call an ambulance!|Туслаарай! Түргэн тусламж дуудаарай!
b|Emergency services. What is your emergency?|Яаралтай тусламжийн алба. Юу болсон бэ?
a|There has been an accident on Main Street.|Төв гудамжинд осол гарлаа.
b|Is anyone hurt? Please stay calm.|Хэн нэгэн гэмтсэн үү? Тайван байгаарай.
a|Yes, a man is lying on the road and he can't move.|Тийм, нэг эр зам дээр хэвтэж байна, хөдөлж чадахгүй байна.
b|Please give me the exact address.|Яг хаягийг хэлнэ үү.
a|It's near the bus stop, opposite the bank.|Автобусны буудлын ойр, банкны эсрэг талд.
b|Help is on the way. Don't move him.|Тусламж явж байна. Түүнийг битгий хөдөлгөөрэй.
a|There is a fire in the building! Call the fire brigade!|Барилгад гал гарлаа! Гал унтраах албыг дуудаарай!
b|Leave the building now and stay away from the smoke.|Одоо барилгаас гарч, утаанаас хол байгаарай.
a|My wallet was stolen. I want to report a theft.|Миний түрийвч алдагдлаа. Би хулгайн гэмт хэрэг мэдүүлэх гэсэн юм.
b|When and where did it happen?|Хэзээ, хаана болсон бэ?
a|About an hour ago, on the train.|Нэг цагийн өмнө, галт тэргэнд.
b|Can you describe the person you saw?|Таны харсан хүнийг дүрсэлж чадах уу?
a|I've lost my passport. What should I do?|Би паспортоо гээчихлээ. Яах ёстой вэ?
b|Please report it to the police and contact your embassy.|Цагдаад мэдүүлээд, элчин сайдын яамтайгаа холбогдоорой.
a|My friend is not breathing! Please hurry!|Найз минь амьсгалахгүй байна! Хурдан хүрээд ирээрэй!
b|Stay with him. I'll tell you what to do.|Түүнтэй хамт байгаарай. Би юу хийхийг хэлье.
a|I feel very dizzy and my chest hurts.|Миний толгой маш их эргэж, цээж минь өвдөж байна.
b|Sit down and try to breathe slowly.|Суугаад аажуухан амьсгалахыг хичээгээрэй.
a|Thank you for coming so quickly.|Ийм хурдан ирсэнд баярлалаа.
b|You did the right thing by calling us.|Та бидэнд залгаж зөв хийлээ.
"""),
    _t("salon", "At the hair salon", "Үсчинд", "salon", """
a|Hello, do you have any free appointments today?|Сайн байна уу, өнөөдөр сул цаг байна уу?
b|Yes, we have a space at four o'clock.|Тийм, дөрвөн цагт сул цаг байна.
b|Please take a seat. Would you like a coffee?|Суугаарай. Кофе уух уу?
a|No, thank you. I'm fine.|Үгүй, баярлалаа. Би зүгээр.
b|What would you like to do today?|Өнөөдөр юу хийлгэх вэ?
a|I'd like a haircut, please. Just a trim.|Үсээ засуулмаар байна. Зүгээр л үзүүрийг нь.
b|How much would you like me to take off?|Хэдийг хасах вэ?
a|About two centimetres. I want to keep it long.|Хоёр сантиметр орчим. Би урт хэвээр нь байлгамаар байна.
b|Shall I wash your hair first?|Эхлээд үсийг чинь угаах уу?
a|Yes, please. The water isn't too hot, is it?|Тийм. Ус хэт халуун биш байгаа биз?
b|Would you like a fringe, or shall I leave it?|Хөмсөг дээрх үс үлдээх үү, эсвэл хэвээр нь бүү хөндөх үү?
a|Just a short fringe, but not too short.|Богино хэвээр, гэхдээ хэтэрхий богино биш.
a|Could you cut it a little shorter at the back?|Ар талыг нь жаахан богино болгож болох уу?
b|Of course. Tell me if it's too short.|Мэдээж. Хэтэрхий богино бол надад хэлээрэй.
a|I'd like to dye my hair dark brown.|Би үсээ хар хүрэн өнгөөр будуулмаар байна.
b|It takes about an hour, is that all right?|Нэг цаг орчим болно, зүгээр үү?
a|Can you blow-dry it and style it, please?|Үсийг хатааж, засаж өгөх үү?
b|Here is the mirror. Do you like it?|Толь энд байна. Таалагдаж байна уу?
a|It looks wonderful. Thank you so much.|Гайхалтай харагдаж байна. Маш их баярлалаа.
b|That's thirty thousand tugrik, please.|Гучин мянган төгрөг болно.
a|Can I book my next appointment now?|Дараагийн цагаа одоо авч болох уу?
b|Of course. How about next month, same day?|Мэдээж. Ирэх сард яг ийм өдөр байвал яасан бэ?
"""),
    _t("online", "Online shopping and returns", "Онлайн худалдаа, буцаалт", "online", """
a|I'd like to order these shoes in size thirty-nine.|Би эдгээр гутлыг гучин есөн размераар захиалмаар байна.
b|They are in stock. Would you like to add them to your basket?|Бараа байгаа. Сагсанд нэмэх үү?
a|How long does delivery take?|Хүргэлт хэр удаан үргэлжлэх вэ?
b|Standard delivery takes three to five working days.|Энгийн хүргэлт ажлын гурваас таван өдөр.
a|Is there a charge for delivery?|Хүргэлтийн төлбөртэй юу?
b|Delivery is free for orders over fifty thousand tugrik.|Тавин мянган төгрөгөөс дээш захиалгад хүргэлт үнэгүй.
a|Can I pay when the parcel arrives?|Илгээмж ирэхэд төлж болох уу?
b|Yes, you can choose cash on delivery at checkout.|Тийм, төлбөр хийхдээ хүлээн авахдаа төлөх сонголтыг сонгоорой.
a|I haven't received a confirmation email.|Би баталгаажуулах имэйл аваагүй байна.
b|Please check your spam folder, or give me your order number.|Спам хавтсаа шалгаарай, эсвэл захиалгын дугаараа хэлээрэй.
a|Where is my order? It was supposed to arrive yesterday.|Миний захиалга хаана байна? Өчигдөр ирэх ёстой байсан.
b|Let me track it. It is out for delivery today.|Би мөрдөөд үзье. Өнөөдөр хүргэлтэд гарсан байна.
a|The parcel I received is damaged.|Миний авсан илгээмж гэмтсэн байна.
b|I'm very sorry. Could you send us a photo of it?|Маш их уучлаарай. Зургийг нь бидэнд илгээж өгөх үү?
a|I'd like to return this jacket. It's too small.|Би энэ хүрмийг буцаамаар байна. Хэт жижиг байна.
b|You can return it within thirty days if it is unused.|Хэрэглээгүй бол гучин хоногийн дотор буцааж болно.
a|Do I have to pay for the return?|Буцаалтын төлбөрийг би төлөх ёстой юу?
b|No, we will send you a free return label.|Үгүй, бид танд үнэгүй буцаалтын шошго илгээнэ.
a|When will I get my money back?|Мөнгөө хэзээ буцааж авах вэ?
b|The refund will arrive in five to seven working days.|Буцаан олголт ажлын таваас долоон өдөрт орно.
a|Can I exchange it for a bigger size instead?|Үүнийг оронд нь том размераар сольж болох уу?
b|Yes, I'll arrange the exchange for you.|Тийм, би танд солилтыг зохицуулж өгье.
"""),
]
