"""Full-length IELTS Academic Reading tests: three passages of about 700-900 words and 40 questions in 60 minutes.

All passages and questions are original text written for this platform. The structure (passage length, order of question
types and the Not Given statements) follows the public description of the Academic Reading paper; nothing is copied from a
published test."""
from app.seed.ielts_sets_lib import finish
from app.seed.ielts_tests_data import TFNG, YNNG, gap, mcq, tfng, ynng


def match(n, prompt, keys, answer, explanation=""):
    return {"n": n, "type": "matching", "prompt": prompt, "options": [{"key": k, "text": ""} for k in keys],
            "answer": {"key": answer}, "explanation": explanation, "explanation_mn": ""}


def ending(n, prompt, endings, answer, explanation=""):
    return {"n": n, "type": "matching", "prompt": prompt, "options": [{"key": k, "text": t} for k, t in endings],
            "answer": {"key": answer}, "explanation": explanation, "explanation_mn": ""}


# ------------------------------------------------------------------ Test 1 ------------------------------------------------
P1 = """The sound of the sea

For most of human history, people thought of the deep ocean as a silent world. The explorer Jacques Cousteau gave his best-known book the title The Silent World, and for decades the phrase seemed accurate. Divers heard little more than their own breathing, and the first underwater microphones, called hydrophones, were so crude that they recorded mainly the noise of their own cables. It was only in the twentieth century, when navies began listening for enemy submarines, that scientists realised how much was going on beneath the surface.

Sound is, in fact, the most important sense for many marine animals. Light fades quickly in water: below about two hundred metres there is very little of it, and in the deepest layers there is none at all. Sound, by contrast, travels roughly four times faster in water than in air and can cross hundreds of kilometres in the right conditions. Whales, dolphins, fish and even some shrimps rely on it to find food, avoid predators and keep in touch with others of their species.

The best-known marine sounds are the songs of humpback whales. Males sing complex patterns that can last for twenty minutes or more and are repeated for hours. Remarkably, all the males in one population sing almost the same song at any given time, and the song gradually changes from one season to the next. Researchers once believed that the songs were mainly a way of attracting females, but recordings show that they are also sung far from the breeding grounds, so their purpose is still debated. Dolphins, meanwhile, use rapid clicks to build up a kind of sound picture of their surroundings, a method known as echolocation. A dolphin can tell the difference between objects of similar shape that are several metres away.

Listening to the sea has become much easier. Modern recorders can be anchored to the sea floor and left for six months or more, storing tens of thousands of hours of sound. Nobody could listen to so much material, so researchers now train computer programs to pick out the calls of particular species, in the same way that a person learns to recognise a bird by its song. The results have surprised even experienced biologists. Whales once thought to be rare have been detected in areas where no ship had ever reported them, and the seasonal movements of some species have been mapped for the first time.

Even small animals are far from silent. Snapping shrimps, which are only a few centimetres long, produce a loud crack by closing an enlarged claw so fast that a bubble forms and collapses. Where thousands live together on a reef, the combined noise sounds like frying bacon. Biologists have also found that young fish listen to the sounds of a healthy reef, such as the grunting of adult fish, and use them to find their way home from the open sea. A reef damaged by storms or by warming water is much quieter, and fewer young fish settle there.

Into this world of natural sound, humans have introduced a growing amount of noise. Since the 1950s the number of commercial ships has increased several times over, and the low rumble of their engines can be detected across entire ocean basins. Researchers estimate that in some busy regions the background noise has risen by several decibels in just a few decades. Other sources include drilling, construction at sea and the powerful air guns that are used to search for oil and gas beneath the sea floor. The sonar used by naval vessels is louder still, and has been linked to unusual strandings of beaked whales, deep-diving animals that appear to be especially sensitive.

The effects of noise are not always easy to see. Whales may stop feeding, change the pitch or length of their calls, or move away from favoured areas. In a number of studies, whales living in noisy waters have been found to produce higher levels of stress hormones. For animals that depend on sound to find a mate or a meal, a noisy ocean is a little like a crowded room in which nobody can hear anybody else speak. Because the damage is gradual, it can be years before a decline in a population is noticed, and by then it is hard to say how much of it was caused by noise rather than by fishing or climate change.

There is, however, some encouraging news. Ships can be made quieter. Designers have found that a large part of the noise comes from bubbles that form around the propeller, and a redesigned propeller can reduce it considerably. Slowing ships down helps too: in a trial in a busy channel off the west coast of Canada, vessels were asked to reduce their speed for several weeks, and the underwater noise fell noticeably. Some countries now require quieter engines in new ships, and a few ports offer lower fees to owners who meet the standard. Scientists point out that, unlike many other forms of pollution, noise disappears as soon as the source is switched off, which makes it one of the easier environmental problems to solve."""

P2 = """How paper conquered the world

A. Before paper, people wrote on whatever material was to hand. Clay tablets, papyrus, bamboo strips, silk and animal skin prepared as parchment were all used at different times and in different places. Each had drawbacks, and none could be produced in large quantities at a price that ordinary people could afford. Clay was heavy, bamboo was bulky, silk was extremely expensive, and parchment required the skins of many animals to make a single book. Writing was therefore the privilege of rulers, priests and the wealthy, and most records were kept short.

B. Chinese tradition credits the invention of paper to Cai Lun, an official at the imperial court, who presented his work in the year 105. Archaeologists, however, have found fragments of older paper, so he probably improved an existing process rather than inventing a new one. The method was simple. Fibres from bark, hemp, old rags and even fishing nets were soaked and pounded into a pulp, mixed with water and lifted from a vat on a fine screen. The thin layer of fibre that remained was pressed and dried in the sun. Because the raw materials were cheap and common, and because a family of workers could produce several hundred sheets in a day, paper soon replaced silk and bamboo for everyday writing, and it was also used for wrapping, wallpaper and, much later, money.

C. For several centuries the Chinese kept the secret within their borders. Paper reached Korea and then Japan, where Buddhist monks needed large quantities of it to copy their scriptures, by about the year 600. Its journey westward is less clear. A popular story tells how Chinese papermakers were captured by an Arab army near the city of Talas in 751 and taught their craft in Samarkand. Many historians now doubt this account, since paper was probably already known in Central Asia through trade. What is certain is that Samarkand became a famous centre of production, and its paper was exported across the region.

D. It was in the Islamic world that paper first changed society on a large scale. A mill was established in Baghdad in the late eighth century, and others soon followed in Damascus, Cairo and cities in Spain. Paper was far cheaper than parchment, and its low cost encouraged the copying of books on every subject, from medicine to poetry. Chroniclers of the period describe streets in Baghdad lined with booksellers, and public libraries holding thousands of volumes. Writers and scholars benefited as well. A scribe who had once been forced to save every scrap of parchment could now draft, correct and rewrite, and the practice of keeping notebooks became common among students. Paper also made it possible for governments to keep detailed records of taxes, land and correspondence, so that large empires could be administered more efficiently and orders could travel quickly across great distances.

E. Europe adopted paper slowly. It arrived through Spain and Italy in the twelfth century, but many Europeans distrusted it. They believed that parchment was stronger and more dignified, and some rulers even forbade the use of paper for official documents. Over time, however, the practical advantages became impossible to ignore: a sheet of paper cost a fraction of the price of parchment, took up far less space on a shelf and could be produced wherever there was running water. Italian makers gradually overcame these doubts. They introduced water-powered hammer mills, which beat the rags into pulp far faster than workers could by hand, and they coated the finished sheets with gelatin so that ink would not spread. They also began to add watermarks, small designs pressed into the sheet, which identified the maker and acted as a guarantee of quality.

F. The invention of the printing press in Germany around 1450 transformed the market. Within fifty years millions of books had been printed, and every one of them needed paper. Makers relied almost entirely on old linen clothing, and rags became so valuable that collectors travelled from village to village to buy them. As supplies ran short, makers began to experiment with other fibres. Straw, cotton and various grasses were tried, and in the nineteenth century a process for making pulp from wood finally solved the problem. Cheap paper then made newspapers, schoolbooks and cheap novels available to ordinary families.

G. Predictions that digital screens would end the use of paper have not come true. Worldwide, hundreds of millions of tonnes are produced every year, much of it for packaging rather than writing. Many countries now recycle the majority of their paper, and recycled fibre has become a major raw material for new sheets, boxes and newspapers alike. The story of paper is a reminder that a humble invention can have enormous consequences: it lowered the cost of knowledge, helped governments and religions to spread their ideas, and made mass education possible."""

P3 = """Is attention for sale?

In 1971 the economist Herbert Simon made an observation that has since become famous. A wealth of information, he wrote, creates a poverty of attention. At the time he was thinking of reports and memos in large organisations. Half a century later his remark describes our daily lives far better. Every time we pick up a phone, hundreds of messages, videos and advertisements are competing for a few seconds of our time, and a whole industry has grown up around the business of winning that competition.

The reason is simple. Many popular apps are free to use, and the companies that run them earn their money from advertising. The longer people stay on the app, the more advertisements they see, so designers talk openly about "engagement" and try to increase it. Features such as endless scrolling, videos that start automatically and badges that show how many messages are waiting are all intended to keep us looking. Some notifications are deliberately unpredictable: sometimes there is a message, sometimes nothing, and it is this uncertainty that makes checking so hard to resist. Several former employees of technology companies have compared the effect to a slot machine, which rewards its players at irregular intervals.

Defenders of the industry reply that nobody is forced to use these products. Users, they argue, benefit greatly: services are free, families separated by distance can talk every day, and small businesses reach customers they could never have found otherwise. They also remind critics that every new medium has been accused of damaging the minds of the young. In the eighteenth century people worried about novels, and in the twentieth about radio and television. This comparison is partly fair, and it is a useful warning against panic. Yet it overlooks two important differences. Earlier media were the same for every viewer, whereas today's apps learn what interests each person and adjust what they show accordingly. And no earlier medium fitted in a pocket and travelled everywhere with its owner.

The evidence about harm is more mixed than newspaper headlines suggest. Large surveys of teenagers have found that heavy use of social media is linked to lower wellbeing, but the average effect is small and varies enormously from one young person to another. Some are clearly affected; many are not. In one series of experiments, volunteers agreed to give up social media for a month. Some reported feeling calmer and sleeping better, while others noticed no difference at all, and a few missed their friends so much that they were relieved when the month ended. Such results do not show that the technology is harmless, but they do suggest that simple claims about "an addicted generation" are misleading.

Concentration is a related concern. One widely reported study found that students performed worse on memory tests when their phones were placed on the desk in front of them, even when the devices were switched off. The researchers argued that part of the brain was busy resisting the temptation to check. The finding was quoted in countless articles, yet some attempts to repeat it have failed to produce the same result. It would be wise, therefore, to treat it with caution, while accepting that the question deserves further research.

Quality matters as well as quantity. Psychologists who study attention point out that the difficulty is not only the number of minutes spent on a screen but the way those minutes are divided. A person who stops work every few minutes to glance at a message needs time to return to the original task, and a long afternoon can be lost in this way without any single interruption feeling serious. Many people say that they read fewer books than they used to, not because they have less free time but because they find it harder to remain with one text for an hour. Whether this is a permanent change or a habit that can be reversed is still unclear.

Governments have begun to respond. Several countries have banned phones from classrooms, and parents generally welcome the change. Others have introduced design codes that limit the data that can be collected from children, or laws that give employees the right to ignore work messages outside their working hours. These measures are popular, but so far there is little evidence on whether they improve results in school or reduce stress at work, and it would be unwise to assume that they do.

What, then, should individuals do? Advice to rely on willpower alone is unconvincing, since the products are designed by experts whose job is to make resistance difficult. A more promising approach is to change the settings: to switch off notifications that are not needed, to stop videos from playing automatically and to keep the phone out of the bedroom. In the end, however, responsibility cannot rest with individuals alone. Companies are unlikely to give up a profitable business model simply because they are asked politely. Yet if users, parents and legislators continue to press for change, even the most successful companies may find that it is in their interest to compete for our trust rather than merely for our time."""

ENDINGS = [("A", "to keep users engaged for longer."), ("B", "give employees the right to ignore messages outside working hours."),
           ("C", "users benefit from free services and contact with relatives."), ("D", "too much information leads to a shortage of attention."),
           ("E", "reduce the cost of advertising."), ("F", "make phones cheaper for children.")]

TEST_1 = [
    {"title": "Passage 1: The sound of the sea", "title_mn": "1-р эх: Далайн дуу чимээ", "minutes": 20, "passage": P1,
     "instructions": "Questions 1-7: Complete the notes. Write ONE WORD ONLY from the passage for each answer.  Questions 8-13: Do the statements agree with the information in the passage? Choose TRUE, FALSE or NOT GIVEN.",
     "instructions_mn": "1-7: Тэмдэглэлийг бөглөнө үү. Эхээс НЭГ ҮГ ЛЭЭ бичнэ.  8-13: Өгүүлбэрүүд эхийн мэдээлэлтэй тохирч байна уу? TRUE, FALSE эсвэл NOT GIVEN сонгоно уу.",
     "questions": [
         gap(0, "Early hydrophones mainly recorded the noise of their own ______.", ["cables", "cable"], "Paragraph 1."),
         gap(0, "Navies began to listen for enemy ______ in the twentieth century.", ["submarines", "submarine"], "Paragraph 1."),
         gap(0, "Below about two hundred metres there is very little ______.", ["light"], "Paragraph 2."),
         gap(0, "Sound travels roughly ______ times faster in water than in air.", ["four", "4"], "Paragraph 2."),
         gap(0, "Dolphins use rapid ______ to build up a sound picture of their surroundings.", ["clicks", "click"], "Paragraph 3."),
         gap(0, "Snapping shrimps make a crack by closing an enlarged ______.", ["claw"], "Paragraph 4."),
         gap(0, "Young fish use the sounds of a healthy ______ to find their way home.", ["reef"], "Paragraph 4."),
         tfng(0, "The first hydrophones were accurate and reliable.", "false", "Paragraph 1 says they were crude."),
         tfng(0, "In one population, males sing almost the same song at the same time.", "true", "Paragraph 3."),
         tfng(0, "Researchers agree that humpback songs exist only to attract females.", "false", "Paragraph 3: the purpose is still debated."),
         tfng(0, "A dolphin can tell apart objects of similar shape that are several metres away.", "true", "Paragraph 3."),
         tfng(0, "Ship noise has been recorded in the Arctic Ocean.", "not given", "The passage does not mention the Arctic."),
         tfng(0, "Underwater noise stops when its source is switched off.", "true", "Last paragraph."),
     ]},
    {"title": "Passage 2: How paper conquered the world", "title_mn": "2-р эх: Цаас дэлхийг хэрхэн байлдан дагуулсан бэ", "minutes": 20, "passage": P2,
     "instructions": "Questions 14-19: The passage has seven paragraphs, A-G. Which paragraph contains the following information? You may use any letter more than once.  Questions 20-23: Complete the summary. Write NO MORE THAN TWO WORDS from the passage for each answer.  Questions 24-26: Choose the correct letter, A, B or C.",
     "instructions_mn": "14-19: Эх 7 догол мөртэй (A-G). Дараах мэдээлэл аль догол мөрөнд байна вэ? Үсгийг олон удаа ашиглаж болно.  20-23: Хураангуйг бөглөнө үү. Эхээс ХОЁРООС ИЛҮҮГҮЙ ҮГ бичнэ.  24-26: Зөв үсгийг (A, B эсвэл C) сонгоно уу.",
     "questions": [
         match(0, "a list of materials that were used for writing before paper", "ABCDEFG", "A"),
         match(0, "a description of the basic steps for making a sheet of paper", "ABCDEFG", "B"),
         match(0, "a story about prisoners of war that many historians doubt", "ABCDEFG", "C"),
         match(0, "a comparison between the cost of paper and the cost of an earlier material", "ABCDEFG", "D"),
         match(0, "an explanation of how Italian makers improved their product", "ABCDEFG", "E"),
         match(0, "a reference to the number of books printed after a new machine appeared", "ABCDEFG", "F"),
         gap(0, "Cai Lun's paper was made from bark, hemp, old rags and ______.", ["fishing nets", "nets"], "Paragraph B."),
         gap(0, "Papermaking reached Japan, where Buddhist ______ needed it to copy their scriptures.", ["monks"], "Paragraph C."),
         gap(0, "In the late eighth century a mill was established in ______.", ["baghdad"], "Paragraph D."),
         gap(0, "Italian makers pressed small designs called ______ into the sheet to identify who had made it.", ["watermarks", "watermark"], "Paragraph E."),
         mcq(0, "What does the writer say about the traditional account of Cai Lun?",
             [("A", "It is confirmed by written records."), ("B", "Earlier finds suggest that paper existed before his time."), ("C", "It was invented by Arab historians.")], "B", "Paragraph B."),
         mcq(0, "What effect did cheap paper have in the Islamic world?",
             [("A", "It reduced the number of libraries."), ("B", "It helped governments to keep more records."), ("C", "It made parchment more valuable.")], "B", "Paragraph D."),
         mcq(0, "What led makers in Europe to try new fibres?",
             [("A", "A fall in demand for books."), ("B", "A shortage of old linen."), ("C", "A ban on printing.")], "B", "Paragraph F."),
     ]},
    {"title": "Passage 3: Is attention for sale?", "title_mn": "3-р эх: Анхаарал зарагдаж байна уу?", "minutes": 20, "passage": P3,
     "instructions": "Questions 27-30: Choose the correct letter, A, B or C.  Questions 31-34: Complete each sentence with the correct ending, A-F.  Questions 35-40: Do the statements agree with the views of the writer? Choose YES, NO or NOT GIVEN.",
     "instructions_mn": "27-30: Зөв үсгийг (A, B эсвэл C) сонгоно уу.  31-34: Өгүүлбэр бүрийг зөв төгсгөлөөр (A-F) гүйцээнэ үү.  35-40: Өгүүлбэрүүд зохиогчийн үзэлтэй тохирч байна уу? YES, NO эсвэл NOT GIVEN сонгоно уу.",
     "questions": [
         mcq(0, "What point does the writer make about Herbert Simon's remark?",
             [("A", "Later research has proved it wrong."), ("B", "It describes a problem that has become more serious."), ("C", "It applies only to advertising.")], "B", "Paragraph 1."),
         mcq(0, "Why do some former employees compare notifications to a slot machine?",
             [("A", "Both give rewards at unpredictable times."), ("B", "Both are mainly used by adults."), ("C", "Both are cheap to produce.")], "A", "Paragraph 2."),
         mcq(0, "What is the writer's view of the argument that every new medium has been criticised?",
             [("A", "It is completely mistaken."), ("B", "It is partly fair but incomplete."), ("C", "It proves that such worries are always justified.")], "B", "Paragraph 3."),
         mcq(0, "What does the writer say about the experiments in which people gave up social media?",
             [("A", "The results varied between volunteers."), ("B", "All the volunteers felt happier."), ("C", "Nobody noticed any difference.")], "A", "Paragraph 4."),
         ending(0, "Herbert Simon suggested that", ENDINGS, "D", "Paragraph 1."),
         ending(0, "Designers use features such as automatic video playing", ENDINGS, "A", "Paragraph 2."),
         ending(0, "Defenders of the industry argue that", ENDINGS, "C", "Paragraph 3."),
         ending(0, "Some countries have introduced laws that", ENDINGS, "B", "Paragraph 6."),
         ynng(0, "The writer believes that many apps are designed to be used for as long as possible.", "yes", "Paragraph 2."),
         ynng(0, "The writer thinks that most teenagers are seriously harmed by social media.", "no", "Paragraph 4: the average effect is small."),
         ynng(0, "The writer thinks the finding about phones on desks should be treated with caution.", "yes", "Paragraph 5."),
         ynng(0, "The writer believes that school phone bans have been proved to improve results.", "no", "Paragraph 6."),
         ynng(0, "The writer thinks that public pressure may eventually change how companies behave.", "yes", "Paragraph 7."),
         ynng(0, "The writer has personally given up social media.", "not given", "Not mentioned."),
     ]},
]


READING = {1: TEST_1}  # set number -> parts (replaces the short passages of that set)
