"""Full-length Reading, set 4 (original text)."""
from app.seed.ielts_full_reading import ending, match
from app.seed.ielts_tests_data import gap, mcq, tfng, ynng

N = 4

P1 = """How birds find their way

Every year, billions of birds travel thousands of kilometres between their breeding grounds and the places where they spend the winter. The Arctic tern makes the longest journey of all, flying from the far north to the edge of Antarctica and back again, a round trip of around seventy thousand kilometres. The bar-tailed godwit flies from Alaska to New Zealand without stopping once, crossing more than eleven thousand kilometres of open ocean in about a week and a half. These feats raise an obvious question: how do small animals with brains no bigger than a nut manage to navigate so accurately?

The simplest answer is that they use several methods at the same time. During the day, many birds rely on the sun. Since the sun moves across the sky, a bird that uses it as a compass must also know the time, and experiments have shown that birds possess an internal clock that allows them to correct for the sun's movement. Starlings that were kept in a room with an artificial sun and then moved to a different position adjusted their direction exactly as the theory predicted, which suggests that the sun compass is an inherited ability rather than a skill learned from parents.

Many species migrate at night, and these birds use the stars. In a famous series of experiments in the 1960s, an American researcher placed young indigo buntings in a planetarium and recorded the direction in which they tried to fly. When the artificial sky showed the real pattern of stars, the birds fluttered towards the south, but when the sky was rotated, the birds changed direction accordingly. Further tests showed that the birds did not memorise individual stars. Instead, they had learned to recognise the point in the sky around which the stars appear to turn, a point that is almost fixed and which lies close to the North Star.

A third method is the most surprising. In the 1960s a German scientist named Wolfgang Wiltschko discovered that European robins kept in cages became restless in the migration season and hopped in the direction in which they would normally fly. When he changed the magnetic field around the cage with coils of wire, the robins changed direction as well, even though they could see nothing that had altered. Birds, it seems, can sense the Earth's magnetic field, and recent research suggests that the sensor may lie in the eye, where a light-sensitive protein could allow the bird to see the field as a pattern superimposed on its normal vision.

Landmarks and smell are also important, especially near the end of the journey. Homing pigeons released far from their loft will often follow roads and railway lines, and in one well-known experiment pigeons were seen to turn at the same junctions as the motorway beneath them. Seabirds such as shearwaters seem to be guided by smell when they cross the open ocean, and birds that were prevented from smelling lost their way on the return to their nests, although their ability to fly was not affected. Birds that have made the journey before also remember the places where they found food and shelter.

Navigation is not perfect. Strong winds and storms sometimes carry birds far from their route, and bird-watchers are delighted when a rare visitor from another continent appears in their garden. Young birds that travel for the first time without an experienced guide are especially likely to go wrong, and many do not return. Yet those that survive learn quickly. When researchers moved adult birds hundreds of kilometres from their usual route, they corrected the error and reached their destination, while young birds that had been displaced continued in the original direction and ended up in the wrong place.

Understanding these skills has practical value. As cities grow and the climate changes, migratory birds face new dangers. Bright lights confuse night migrants, causing them to circle buildings until they are exhausted, and some cities now switch off lights on the nights when large flocks are expected to pass. Wind farms, power lines and the loss of wetlands where birds rest on their way pose further threats. By learning how birds find their way, conservationists hope to predict where they will be at a given time, and to protect the places that matter most."""

P2 = """The value of free time

A. Most people say that they would like to have more free time, and a good many believe that their parents and grandparents had more of it. In fact, the historical picture is rather different. For most of the nineteenth century, factory workers in Europe and North America laboured for twelve hours a day, six days a week, and a holiday was a luxury. The movement to shorten the working day, which gathered strength in the 1880s, was one of the major achievements of the labour movement, and its slogan of eight hours for work, eight hours for rest and eight hours for what we will, was famous.

B. The philosopher Aristotle argued that leisure was the purpose of work. We work, he said, in order to have leisure, just as we fight wars in order to have peace. For him, free time was not idleness but the opportunity to pursue music, philosophy and conversation, the activities that make a life worth living. Modern writers have taken up the idea in a different form. Psychologists have found that people who have time for activities that they have chosen themselves report higher satisfaction with life than those whose spare hours are filled with obligations, even if the total number of free hours is the same.

C. The five-day week was a more recent invention. When the American manufacturer Henry Ford introduced it in his factories in 1926, many people thought that he had made a foolish mistake. In fact, productivity did not fall, and Ford admitted that he had hoped workers with a weekend off would have the time and the money to buy the products they made. Other employers gradually followed, and by the middle of the century the two-day weekend was normal in many countries.

D. Today a new discussion has begun about whether a shorter week is possible. In Iceland, trials involving several thousand workers in offices, schools and hospitals were conducted between 2015 and 2019, and in almost all cases productivity stayed the same or improved while employees reported less stress. A larger pilot in Britain in 2022 produced similar results, and most of the companies that took part decided to continue with a four-day week. Critics point out that not all jobs can be compressed in this way. Nurses, teachers and shop assistants cannot simply do the same work in less time, and the trials were generally held in organisations that volunteered.

E. For children, the issue is different. Many educators now worry that young people have too little unstructured time. A typical child in a wealthy country spends the day at school, followed by homework, music lessons and sport, with the result that there is hardly any time in which they can decide for themselves what to do. Researchers believe that free play teaches children to solve problems, negotiate with others and manage their feelings. A study of young adults found that those who had played freely as children coped better with difficulties than those whose childhoods had been closely supervised.

F. Boredom, which most of us try to avoid, may also be valuable. When people are not occupied, the mind begins to wander, and in experiments, volunteers who had spent a few minutes on a dull task produced more creative answers to a problem afterwards than those who had gone straight to it. Many writers and scientists describe having their best ideas while walking or taking a bath. The constant availability of entertainment on a phone makes it easy to fill every quiet moment, and it is possible that we are losing the habit of daydreaming.

G. This does not mean that free time should be spent doing nothing. The evidence suggests that the best use of leisure combines rest with activities that involve some effort and a sense of progress, such as learning an instrument, gardening or playing a team sport. Passive entertainment, such as watching television for hours, is relaxing in the short term but is less likely to leave people feeling that the time has been well spent. As working lives continue to change, the question of how to use freedom may become as important as the question of how to win it."""

P3 = """Irrigation in the ancient world

Farming began in regions where rain fell regularly, but the earliest great civilisations arose in places where it did not. The people of Mesopotamia, between the Tigris and Euphrates rivers, of Egypt along the Nile, of the Indus valley and of northern China all lived in dry or seasonally dry lands, and all depended on irrigation, the artificial supply of water to crops. Without it, none of these societies could have produced the surplus of food that allowed cities, governments and writing to develop.

The simplest method was to take advantage of natural floods. In Egypt, the Nile rose every summer and covered the land beside the river with a layer of water and fertile mud. Farmers built low walls of earth to divide the land into basins, which held the water for several weeks until the soil was soaked, then released it back into the river before sowing. This system required cooperation rather than advanced technology, but it was remarkably reliable and lasted for thousands of years. When the flood failed, however, the consequences could be terrible, and records describe years of famine.

In Mesopotamia the rivers were less predictable, and engineers dug canals to carry water from the river to fields at some distance. These canals had to be cleaned of silt regularly, and the labour needed to maintain them was organised by the state. Historians have argued that the need to coordinate this work encouraged the growth of strong central governments, although the exact relationship between irrigation and political power is still debated. Some of the earliest laws that survive, written about four thousand years ago, include rules about the responsibility of a farmer whose neglect of a canal bank caused flooding on a neighbour's land.

Lifting water to a higher level was a further problem. The Egyptians developed the shadoof, a long pole balanced on a post, with a bucket on one end and a heavy weight on the other, which allowed a single person to raise water about two metres. Later, waterwheels and screws, often attributed to Greek engineers, made it possible to lift larger quantities, and animals were harnessed to turn them. In many parts of the Middle East these devices were still in use only a few decades ago.

Some of the most ingenious systems were designed for places with no surface water at all. In ancient Persia, engineers dug a series of underground tunnels known as qanats, which carried water from the foot of the mountains to villages many kilometres away. The tunnels ran on a gentle slope so that the water flowed by gravity, and because they were covered, very little was lost through evaporation. Qanats were built and repaired by specialist workers, and thousands of them are still in use in Iran and neighbouring countries today.

In China, a famous project at Dujiangyan, begun around 256 BC, solved the opposite problem. A river that regularly flooded a large plain was divided into two channels by a man-made island, so that excess water was carried away while a measured amount was directed into canals for irrigation. The design did not require a dam, which would have been destroyed by silt, and it is still used to supply water to millions of people. Its builders understood, it seems, that working with the river was more effective than trying to control it.

Irrigation was not without risk. In southern Mesopotamia, farmers watered their fields for centuries with river water that contained small quantities of salt. In the hot climate, the water evaporated and the salt remained, gradually building up in the soil. Records suggest that wheat, which is sensitive to salt, was progressively replaced by barley, which is more tolerant, and that yields fell sharply. Many historians believe that this slow poisoning of the land contributed to the decline of some of the early cities, though other factors, such as war and changes in the course of the rivers, probably played a part as well.

The lessons of the ancient farmers are still relevant. Irrigated land provides about a fifth of the world's cultivated area and produces roughly twice as much per hectare as land that depends on rain, but salt, falling water tables and competition for supplies threaten the future of many systems. Engineers have begun to study traditional methods such as the qanat to learn how communities managed scarce water for thousands of years without exhausting it, and some projects have restored old channels with modern materials, combining ancient principles with modern knowledge."""

E4 = [("A", "a design that did not need a dam."), ("B", "it was carried out by a state organisation."), ("C", "a long pole balanced on a post."),
      ("D", "underground tunnels with a gentle slope."), ("E", "plants that are sensitive to salt."), ("F", "a layer of fertile mud.")]

TEST = [
    {"title": "Passage 1: How birds find their way", "title_mn": "1-р эх: Шувууд замаа хэрхэн олдог вэ", "minutes": 20, "passage": P1,
     "instructions": "Questions 1-4: Choose the correct letter, A, B or C.  Questions 5-10: Do the statements agree with the information in the passage? Choose TRUE, FALSE or NOT GIVEN.  Questions 11-13: Complete the sentences. Write ONE WORD ONLY from the passage for each answer.",
     "instructions_mn": "1-4: Зөв үсгийг (A, B эсвэл C) сонгоно уу.  5-10: Өгүүлбэрүүд эхийн мэдээлэлтэй тохирч байна уу? TRUE, FALSE эсвэл NOT GIVEN сонгоно уу.  11-13: Өгүүлбэрийг бөглөнө үү. Эхээс НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         mcq(0, "What is the writer's main point in the first paragraph?",
             [("A", "Small birds cannot migrate very far."), ("B", "Birds make journeys that are hard to explain."), ("C", "Migration is becoming less common.")], "B", "Paragraph 1."),
         mcq(0, "What did the experiment with starlings suggest?",
             [("A", "The sun compass is inherited."), ("B", "Starlings learn to navigate from their parents."), ("C", "Starlings cannot use the sun.")], "A", "Paragraph 2."),
         mcq(0, "What did the indigo buntings in the planetarium show?",
             [("A", "They memorise individual stars."), ("B", "They use the point around which the stars turn."), ("C", "They ignore the stars on cloudy nights.")], "B", "Paragraph 3."),
         mcq(0, "What happened when Wiltschko changed the magnetic field around the cage?",
             [("A", "The robins stopped moving."), ("B", "The robins changed direction."), ("C", "The robins became ill.")], "B", "Paragraph 4."),
         tfng(0, "The bar-tailed godwit stops several times on its way to New Zealand.", "false", "Paragraph 1: without stopping."),
         tfng(0, "Birds possess an internal clock that corrects for the movement of the sun.", "true", "Paragraph 2."),
         tfng(0, "Indigo buntings were tested in the 1960s.", "true", "Paragraph 3."),
         tfng(0, "Pigeons have been seen to turn at the same junctions as a motorway.", "true", "Paragraph 5."),
         tfng(0, "Birds that lost their sense of smell could no longer fly.", "false", "Paragraph 5: ability to fly was not affected."),
         tfng(0, "Most birds that are blown off course are found by bird-watchers.", "not given", "Not mentioned."),
         gap(0, "Bright lights confuse night migrants, which circle buildings until they are ______.", ["exhausted"], "Paragraph 7."),
         gap(0, "Some cities switch off lights when large ______ are expected to pass.", ["flocks", "flock"], "Paragraph 7."),
         gap(0, "Young birds that were displaced continued in the original ______.", ["direction"], "Paragraph 6."),
     ]},
    {"title": "Passage 2: The value of free time", "title_mn": "2-р эх: Чөлөөт цагийн үнэ цэн", "minutes": 20, "passage": P2,
     "instructions": "Questions 14-18: The passage has seven paragraphs, A-G. Which paragraph contains the following information? You may use any letter more than once.  Questions 19-23: Do the statements agree with the views of the writer? Choose YES, NO or NOT GIVEN.  Questions 24-26: Complete the sentences. Write NO MORE THAN TWO WORDS from the passage for each answer.",
     "instructions_mn": "14-18: Эх 7 догол мөртэй (A-G). Дараах мэдээлэл аль догол мөрөнд байна вэ? Үсгийг олон удаа ашиглаж болно.  19-23: Өгүүлбэрүүд зохиогчийн үзэлтэй тохирч байна уу? YES, NO эсвэл NOT GIVEN сонгоно уу.  24-26: Өгүүлбэрийг бөглөнө үү. Эхээс ХОЁРООС ИЛҮҮГҮЙ ҮГ бичнэ.",
     "questions": [
         match(0, "a reference to a philosopher's view of the purpose of work", "ABCDEFG", "B"),
         match(0, "a manufacturer's reason for giving workers more time off", "ABCDEFG", "C"),
         match(0, "a criticism of trials of a shorter working week", "ABCDEFG", "D"),
         match(0, "evidence that children benefit from playing freely", "ABCDEFG", "E"),
         match(0, "an example of when ideas may come to scientists and writers", "ABCDEFG", "F"),
         ynng(0, "The writer believes that people in the past always had more free time than people today.", "no", "Paragraph A."),
         ynng(0, "The writer thinks that the amount of free time matters more than how it is used.", "no", "Paragraph B."),
         ynng(0, "The writer suggests that the trials of a shorter week may not apply to every job.", "yes", "Paragraph D."),
         ynng(0, "The writer says that Iceland is the best country in which to work.", "not given", "Not mentioned."),
         ynng(0, "The writer believes that passive entertainment is the best way to spend leisure.", "no", "Paragraph G."),
         gap(0, "The slogan of the eight-hour movement was eight hours for work, eight for rest and eight for what we ______.", ["will"], "Paragraph A."),
         gap(0, "Henry Ford hoped that workers with a weekend off would have the time and the money to buy the ______ they made.", ["products", "product"], "Paragraph C."),
         gap(0, "In experiments, volunteers who spent a few minutes on a dull task gave more ______ answers afterwards.", ["creative"], "Paragraph F."),
     ]},
    {"title": "Passage 3: Irrigation in the ancient world", "title_mn": "3-р эх: Эртний ертөнцийн услалт", "minutes": 20, "passage": P3,
     "instructions": "Questions 27-30: Choose the correct letter, A, B or C.  Questions 31-34: Complete each sentence with the correct ending, A-F.  Questions 35-40: Do the statements agree with the information in the passage? Choose TRUE, FALSE or NOT GIVEN.",
     "instructions_mn": "27-30: Зөв үсгийг (A, B эсвэл C) сонгоно уу.  31-34: Өгүүлбэр бүрийг зөв төгсгөлөөр (A-F) гүйцээнэ үү.  35-40: Өгүүлбэрүүд эхийн мэдээлэлтэй тохирч байна уу? TRUE, FALSE эсвэл NOT GIVEN сонгоно уу.",
     "questions": [
         mcq(0, "Why does the writer say the early civilisations depended on irrigation?",
             [("A", "They lived in dry or seasonally dry lands."), ("B", "They had no rivers."), ("C", "They did not grow wheat.")], "A", "Paragraph 1."),
         mcq(0, "What was the advantage of the Egyptian basin system?",
             [("A", "It needed advanced technology."), ("B", "It was reliable for thousands of years."), ("C", "It never failed.")], "B", "Paragraph 2."),
         mcq(0, "Why did Mesopotamian canals require state organisation?",
             [("A", "They had to be cleaned of silt regularly."), ("B", "They were used for trade."), ("C", "They were very short.")], "A", "Paragraph 3."),
         mcq(0, "What was the effect of salt in southern Mesopotamia?",
             [("A", "Farmers replaced wheat with barley."), ("B", "Farmers stopped using canals."), ("C", "Farmers moved to the mountains.")], "A", "Paragraph 7."),
         ending(0, "The Egyptian shadoof was", E4, "C", "Paragraph 4."),
         ending(0, "Qanats were", E4, "D", "Paragraph 5."),
         ending(0, "The system at Dujiangyan used", E4, "A", "Paragraph 6."),
         ending(0, "The Nile flood left behind", E4, "F", "Paragraph 2."),
         tfng(0, "Irrigation allowed ancient societies to produce a surplus of food.", "true", "Paragraph 1."),
         tfng(0, "The Egyptian system required complicated technology.", "false", "Paragraph 2."),
         tfng(0, "Some early laws made farmers responsible for neglected canal banks.", "true", "Paragraph 3."),
         tfng(0, "The shadoof could raise water about ten metres.", "false", "Paragraph 4: about two metres."),
         tfng(0, "Qanats are no longer in use anywhere.", "false", "Paragraph 5."),
         tfng(0, "The engineers of Dujiangyan were paid by the emperor.", "not given", "Not mentioned."),
     ]},
]
