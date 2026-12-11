"""Level exam variants 2-10 for C2: listening (own recordings) and writing prompts."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.builder import tfng as TF

LISTEN = [
    ("a philosopher on happiness", "аз жаргалын тухай философич",
     "We tend to treat happiness as a destination, something to be reached once certain conditions are met. The difficulty, as philosophers "
     "from Aristotle onwards have noted, is that the conditions keep moving. No sooner have we secured the promotion than we want the next one. "
     "A more promising view locates well-being not in outcomes but in activity: in being absorbed by work that stretches us, and in relationships "
     "we value for their own sake. It follows that the pursuit of happiness may be self-defeating; those who aim at it directly rarely find it.",
     [M("How do we tend to treat happiness?", ["as a destination", "as a habit", "as an illusion"], "as a destination"),
      M("What is the difficulty with this view?", ["The conditions keep moving.", "It is too expensive.", "Nobody agrees."], "The conditions keep moving."),
      M("Where does the alternative view locate well-being?", ["in outcomes", "in activity and relationships", "in wealth"], "in activity and relationships"),
      TF("The speaker believes aiming directly at happiness usually succeeds.", "False"),
      G("We value relationships for their own ___.", ["sake"])]),
    ("a historian on archives", "архивын тухай түүхч",
     "Archives are often imagined as neutral repositories, yet what survives is shaped by decisions about what was worth keeping. Records "
     "of the powerful are preserved with care; those of the poor, or of women, tend to survive by accident, if at all. Historians therefore "
     "have to read documents against the grain, asking not only what they say but why they were written, and whose voices they leave out. "
     "Digitisation has widened access enormously, but it has also created a new bias: material that has not been scanned risks being forgotten.",
     [M("How are archives often imagined?", ["as neutral repositories", "as biased by design", "as incomplete"], "as neutral repositories"),
      M("Which records tend to survive by accident?", ["those of the powerful", "those of the poor and of women", "those of the state"], "those of the poor and of women"),
      M("What must historians do?", ["trust documents", "read documents against the grain", "avoid archives"], "read documents against the grain"),
      TF("Digitisation has removed all bias from archives.", "False"),
      G("Material that has not been ___ risks being forgotten.", ["scanned"])]),
    ("a scientist on uncertainty", "тодорхойгүй байдлын тухай эрдэмтэн",
     "The public often hears scientists as saying 'we don't know', and concludes that science is unreliable. This misreads the nature of the "
     "enterprise. Uncertainty, properly expressed, is not an admission of failure but a measure of how much confidence the evidence supports. "
     "A forecast that gives a seventy per cent chance of rain is more informative, not less, than one that simply says it will rain. The "
     "challenge for communicators is to convey the degree of doubt without inviting the conclusion that anything goes.",
     [M("What do the public often conclude?", ["that science is unreliable", "that science is certain", "that scientists agree"], "that science is unreliable"),
      M("How does the speaker describe uncertainty?", ["an admission of failure", "a measure of confidence", "a lack of data"], "a measure of confidence"),
      M("Why is the rain forecast example used?", ["to show a probability is informative", "to criticise forecasters", "to explain climate"], "to show a probability is informative"),
      TF("The speaker thinks scientists should hide their doubts.", "False"),
      G("Communicators must avoid inviting the conclusion that anything ___.", ["goes"])]),
    ("an editor on the future of newspapers", "сонины ирээдүйн тухай редактор",
     "Predictions of the death of the newspaper have been made for decades, and have so far proved premature. What has changed is the "
     "business model. Advertising, which once paid for journalism, has migrated to platforms that produce none, leaving publishers to "
     "ask readers to pay directly. Some have succeeded, notably those with a distinctive voice or specialist coverage. For general news, "
     "however, the outlook is bleaker. The risk is not that news disappears but that it becomes available only to those who can afford it.",
     [M("What have predictions about newspapers proved to be?", ["accurate", "premature", "cautious"], "premature"),
      M("Where has advertising gone?", ["to platforms that produce no journalism", "to television", "nowhere"], "to platforms that produce no journalism"),
      M("Who has succeeded with reader payments?", ["publishers with a distinctive voice or specialism", "all publishers", "free papers"], "publishers with a distinctive voice or specialism"),
      TF("The speaker's main fear is that news will vanish entirely.", "False"),
      G("The risk is that news becomes available only to those who can ___ it.", ["afford"])]),
    ("an economist on inequality", "тэгш бус байдлын тухай эдийн засагч",
     "Inequality is frequently discussed as though it were a single phenomenon, but it has several dimensions: income, wealth, opportunity. "
     "A society can be relatively equal in income yet profoundly unequal in wealth, because assets accumulate across generations. What "
     "troubles many economists is less the gap itself than its persistence. If a child's prospects are largely determined by the "
     "circumstances of birth, the claim that rewards follow merit becomes difficult to sustain. That, they argue, is what makes policies on "
     "education and early childhood so consequential.",
     [M("What is said about inequality?", ["It has several dimensions.", "It is one simple figure.", "It has vanished."], "It has several dimensions."),
      M("Why can wealth inequality persist?", ["Assets accumulate across generations.", "Incomes are equal.", "Taxes are low."], "Assets accumulate across generations."),
      M("What troubles many economists most?", ["the gap itself", "its persistence", "its measurement"], "its persistence"),
      TF("The speaker says education policy is unimportant.", "False"),
      G("The claim that rewards follow ___ becomes difficult to sustain.", ["merit"])]),
    ("a critic on translation", "орчуулгын тухай шүүмжлэгч",
     "To translate a poem is, in a sense, to attempt the impossible. Sound, rhythm and connotation rarely survive the crossing intact, and "
     "the translator must decide what to sacrifice. Some favour fidelity to the words, producing versions that are accurate yet lifeless; "
     "others aim to recreate the effect on the reader, at the cost of straying from the original. Neither approach is simply right. What "
     "distinguishes a great translation is that it persuades us the poem could have been written in our own language.",
     [M("Why is poetry translation described as impossible?", ["Sound, rhythm and connotation are hard to keep.", "Poems are too short.", "Words are too many."], "Sound, rhythm and connotation are hard to keep."),
      M("What is the risk of close fidelity?", ["The version may be lifeless.", "It is inaccurate.", "It is too long."], "The version may be lifeless."),
      M("What marks a great translation?", ["It persuades us the poem could be native.", "It is literal.", "It is short."], "It persuades us the poem could be native."),
      TF("The critic thinks one approach is clearly correct.", "False"),
      G("The translator must decide what to ___.", ["sacrifice"])]),
    ("a psychologist on procrastination", "хойшлуулалтын тухай сэтгэл судлаач",
     "Procrastination is commonly attributed to laziness, but the evidence points elsewhere. People put off tasks chiefly to avoid the "
     "unpleasant feelings those tasks provoke: anxiety, boredom or fear of failure. Delay brings short-term relief, which reinforces the "
     "habit, even though the long-term cost is greater stress. Telling procrastinators to try harder therefore misses the point. More "
     "effective are strategies that make the first step small and the feelings manageable, such as committing to ten minutes' work only.",
     [M("What is procrastination commonly attributed to?", ["laziness", "illness", "poverty"], "laziness"),
      M("Why do people put tasks off?", ["to avoid unpleasant feelings", "to save time", "because tasks are easy"], "to avoid unpleasant feelings"),
      M("What strategy is suggested?", ["trying harder", "making the first step small", "working longer"], "making the first step small"),
      TF("Delay brings only long-term relief.", "False"),
      G("Committing to ten minutes' work only makes the feelings ___.", ["manageable"])]),
    ("a diplomat on negotiation", "дипломатчийн яриа",
     "In diplomacy, ambiguity is sometimes a tool rather than a failing. A carefully worded text can allow each party to claim a "
     "victory at home, which may be the only way to secure agreement at all. The danger, of course, is that the ambiguity resurfaces "
     "later as a dispute about what was actually promised. Experienced negotiators therefore weigh the immediate benefit of vagueness "
     "against the likelihood that it will be tested. Where trust is high, a degree of imprecision can be tolerated; where it is low, "
     "precision is the better safeguard.",
     [M("How can ambiguity be useful in diplomacy?", ["Each side can claim victory at home.", "It shortens texts.", "It hides mistakes."], "Each side can claim victory at home."),
      M("What is the danger?", ["It resurfaces as a dispute later.", "It is too expensive.", "It confuses translators."], "It resurfaces as a dispute later."),
      M("When is precision the better safeguard?", ["when trust is low", "when trust is high", "always"], "when trust is low"),
      TF("The diplomat thinks ambiguity should always be avoided.", "False"),
      G("Negotiators weigh the immediate benefit of ___.", ["vagueness"])]),
    ("an ecologist on rewilding", "байгальд эргүүлэн нутагшуулах тухай экологич",
     "Rewilding, the restoration of ecosystems by reintroducing missing species, has captured the public imagination. The return of wolves "
     "to Yellowstone is often cited as proof that restoring a single predator can transform an entire landscape. Ecologists, however, "
     "urge caution: the dramatic effects reported were also influenced by changes in climate and elk numbers, and results elsewhere have "
     "been mixed. Nonetheless, there is a strong case for giving nature room to recover, provided that the communities who live alongside "
     "reintroduced animals are consulted and supported rather than simply expected to adapt.",
     [M("What is rewilding?", ["restoring ecosystems by reintroducing species", "building parks", "banning hunting"], "restoring ecosystems by reintroducing species"),
      M("Why do ecologists urge caution about Yellowstone?", ["Other factors also played a part.", "Wolves failed.", "The data are lost."], "Other factors also played a part."),
      M("What condition do they attach to rewilding?", ["Local communities must be consulted and supported.", "It must be cheap.", "It must be quick."], "Local communities must be consulted and supported."),
      TF("Results of rewilding elsewhere have all been successful.", "False"),
      G("There is a strong case for giving nature room to ___.", ["recover"])]),
]

WRITE = [
    ("Part 3 · Writing. 'In an age of information overload, the ability to ignore is as valuable as the ability to learn.' Discuss, taking account of competing perspectives. Write at least 240 words.",
     "3-р хэсэг · Бичих. «Мэдээллийн хэт ачааллын эриний үед үл тоох чадвар нь сурах чадвар шиг үнэ цэнэтэй.» Өөр өөр байр суурийг тооцон хэлэлц. 240-өөс доошгүй үг.", 240),
    ("Part 3 · Writing. Write an essay evaluating the claim that technological progress inevitably widens the gap between rich and poor. Consider counter-arguments and reach a nuanced conclusion. Write at least 240 words.",
     "3-р хэсэг · Бичих. Технологийн дэвшил баян ядуугийн ялгааг зайлшгүй нэмэгдүүлдэг гэсэн үзлийг үнэлж, эсрэг аргументыг авч үзээд нарийн дүгнэлт хий. 240-өөс доошгүй үг.", 240),
    ("Part 3 · Writing. 'A truly global language would diminish rather than enrich human culture.' To what extent is this convincing? Write at least 240 words.",
     "3-р хэсэг · Бичих. «Үнэхээр дэлхийн нэг хэл нь хүн төрөлхтний соёлыг баяжуулахын оронд хумина.» Энэ нь хэр үнэмшилтэй вэ? 240-өөс доошгүй үг.", 240),
    ("Part 3 · Writing. Some argue that the primary purpose of education is to prepare people for work; others that it is to cultivate informed citizens. Assess both views and argue for your own. Write at least 240 words.",
     "3-р хэсэг · Бичих. Зарим хүн боловсролын гол зорилго нь хүмүүсийг ажилд бэлтгэх, зарим нь мэдлэгтэй иргэн төлөвшүүлэх гэж үздэг. Хоёр байр суурийг үнэлж, өөрийнхөө байр суурийг нотол. 240-өөс доошгүй үг.", 240),
    ("Part 3 · Writing. 'Privacy is a luxury we can no longer afford.' Respond to this statement, examining the trade-offs between security, convenience and individual freedom. Write at least 240 words.",
     "3-р хэсэг · Бичих. «Нууцлал бол бидэнд цаашид зөвшөөрөх боломжгүй тансаглал.» Аюулгүй байдал, тав тух, хувь хүний эрх чөлөөний хоорондын сонголтыг судлан хариул. 240-өөс доошгүй үг.", 240),
    ("Part 3 · Writing. Evaluate the argument that museums should return cultural objects to the countries from which they were taken. Weigh the legal, moral and practical considerations. Write at least 240 words.",
     "3-р хэсэг · Бичих. Музейнүүд соёлын эд өлгийн зүйлийг авсан улс руу нь буцаах ёстой гэсэн аргументыг үнэл. Хууль, ёс суртахуун, практик талыг жинлэ. 240-өөс доошгүй үг.", 240),
    ("Part 3 · Writing. 'Competition brings out the best in people.' Discuss critically, drawing on examples from education, work or sport. Write at least 240 words.",
     "3-р хэсэг · Бичих. «Өрсөлдөөн хүмүүсийн хамгийн сайныг гаргадаг.» Боловсрол, ажил, спортын жишээгээр шүүмжлэлтэй хэлэлц. 240-өөс доошгүй үг.", 240),
    ("Part 3 · Writing. Write a persuasive article for an international readership arguing for or against the view that individuals, not governments, bear the main responsibility for tackling climate change. Write at least 240 words.",
     "3-р хэсэг · Бичих. Уур амьсгалын өөрчлөлттэй тэмцэх гол хариуцлагыг засгийн газар бус хувь хүн хүлээнэ гэсэн үзлийг дэмжсэн эсвэл эсэргүүцсэн олон улсын уншигчдад зориулсан үнэмшилтэй нийтлэл бич. 240-өөс доошгүй үг.", 240),
    ("Part 3 · Writing. 'The more connected we become, the lonelier we feel.' Examine this paradox, considering its causes and what, if anything, can be done. Write at least 240 words.",
     "3-р хэсэг · Бичих. «Бид хэдий чинээ холбогдох тусам ганцаардмал болдог.» Энэ парадоксыг шалтгаан нь юу вэ, юу хийж болох вэ гэдгийг авч үзэж шинжил. 240-өөс доошгүй үг.", 240),
]
