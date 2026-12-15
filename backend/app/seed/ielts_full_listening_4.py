"""Full-length Listening, set 4 (original script, ~3,000 words, 40 questions).

Voices: S1 Coordinator (female) + Caller (male); S2 Presenter (male, British); S3 Sam (male), Lena (female), Prof Reid (male, Australian);
S4 Lecturer (female, Australian)."""
from app.seed.ielts_full_reading import ending
from app.seed.ielts_tests_data import gap, mcq, multi

N = 4

S1 = """Coordinator: Hello, Greenfield Animal Shelter, volunteer office. This is Nadia speaking.
Caller: Hello, my name's Callum Reyes. I saw your notice in the library about volunteers, and I'd like to find out how to apply.
Coordinator: That's wonderful, Callum. We're always looking for more help, especially at weekends. Let me take down a few details. Is that Callum with a C?
Caller: Yes, C, A, L, L, U, M. And the surname is Reyes, R, E, Y, E, S.
Coordinator: Thank you. And what's the best phone number to reach you on?
Caller: It's my mobile. Oh seven eight one four, three two nine, six five oh.
Coordinator: Seven eight one four, three two nine, six five oh. Great. Have you volunteered anywhere before?
Caller: Not with animals, no. But I worked at a children's summer camp for two years, so I'm used to being outdoors and working in a team. I've also got a dog of my own, a spaniel called Biscuit.
Coordinator: That's a good start. Most of our volunteers have never worked in a shelter before. What we need most is reliability. We ask you to commit to at least one session every week for three months.
Caller: That's fine. I'm a student, and my timetable is quite flexible, except on Wednesdays, when I have a lab all day.
Coordinator: Then let me tell you how the sessions work. There are two shifts, a morning one from eight to twelve, and an afternoon shift from one to five. Which would you prefer?
Caller: I'd like the morning one, I think. I'm much better early in the day.
Coordinator: And which day? The weekdays are usually quieter, and the weekends are very busy.
Caller: Saturday would suit me best, because I'm free all day. Although, if you're short on Sundays, I could do that too.
Coordinator: Saturday is perfect. Now, there's a compulsory training session you have to attend before you start. It lasts three hours, and it covers health and safety, how to handle the animals, and what to do in an emergency. The next one is on the fourteenth of March, at ten o'clock.
Caller: The fourteenth, that's a Thursday, isn't it? I'm afraid I can't do that, because of my lab.
Coordinator: Oh, no, you're right, the fourteenth is a Thursday, and I think I've made a mistake. I'm so sorry. The session is on Saturday the sixteenth, not the fourteenth. I've got my calendar mixed up.
Caller: The sixteenth is perfect. At ten o'clock?
Coordinator: Yes, at ten, in the main building. Please arrive about ten minutes early, so that you can sign in.
Caller: And what should I bring?
Coordinator: Wear old clothes and strong shoes, preferably boots, because the kennels are washed every morning and the floor is wet. We'll give you a shelter T-shirt and a pair of gloves. Please don't bring any food or drink for the animals, even as a treat, since some of them are on special diets.
Caller: Understood. And what sort of jobs will I be doing?
Coordinator: In the first month, mostly cleaning, feeding and exercising the dogs. After that, if you're interested, you can help with the cats, or with the small animals, such as rabbits. Some volunteers like working with the visitors who come to adopt a pet, but that needs extra training.
Caller: I think I'd like to start with the dogs. Is there anything I should know about the safety side?
Coordinator: The most important rule is that you never go into a dog's kennel on your own, always with a member of staff. Your supervisor will be Mr Adebayo, who's our senior animal carer. He's been here for fifteen years, and he knows every animal by name.
Caller: Okay. And where exactly is the shelter? I don't have a car.
Coordinator: It's on Mill Lane, about two kilometres outside the town. There's a bus, the number twelve, from the town centre, but it's every hour, so you'd need to check the timetable. Some of our volunteers cycle.
Caller: I'll probably cycle, then. Is there somewhere to leave a bike?
Coordinator: Yes, there's a shed next to the main gate. Don't worry about locking it up, as there's a camera. Now, is there anything else you'd like to ask?
Caller: One thing. Do I need a reference or any kind of check?
Coordinator: We ask for one reference, from a teacher or an employer. And because you may meet children, you'll also need a background check, which we arrange for you. It's free.
Caller: Fine. I'll bring the reference to the training session.
Coordinator: Lovely. So that's Saturday the sixteenth of March at ten. I'll send you an email to confirm, and a form to fill in. Thank you so much for calling, Callum, and we look forward to meeting you.
Caller: Thank you. Goodbye."""

S2 = """Hello, and welcome to this week's edition of Community Matters. I'm Daniel Frost, and today I'm going to tell you about a project in the town of Ashbury that has changed the lives of many local residents: the Ashbury Community Garden. I spoke to the founder, Maria, last Thursday, and I'd like to share some of the things she told me.

The garden began about six years ago. A small group of neighbours noticed that a piece of land behind the old post office had been empty for years. It was covered in rubbish and weeds, and people said it was dangerous. They approached the council, and to their surprise, the council agreed to lease them the land for just one pound a year. That was the start. Within a month, about thirty volunteers had cleared the site, and by the first summer, they had planted vegetables, herbs and the first apple trees.

What I found most striking was how the garden has grown. There are now sixty individual plots, which residents can rent for a small fee, and there's also a large shared area, where everybody works together and the harvest is divided equally. There's a waiting list for the plots, which at the moment is about eight months long. Maria told me that the demand is greatest from people living in flats, who don't have gardens of their own.

The garden isn't only about growing food. One of the most successful initiatives is the school programme. Three local primary schools bring classes there every week, and the children plant seeds, water the beds and learn where food comes from. According to their teachers, children who take part are more willing to try vegetables, which, as any parent knows, is a significant achievement. There's also a project for older people, called Grow Together, which pairs experienced gardeners with those who are lonely or isolated. A number of the participants say that it's the only time during the week that they speak to anyone.

I asked Maria about the biggest challenge they've faced. She said it wasn't money, as you might think, but water. In the first two summers, there was a drought, and they had to carry water in buckets from a tap on the other side of the road. Then a local company donated a large tank, which collects rainwater from the roof of the shed, and that has solved the problem. The second difficulty was vandalism. In the first year, some plants were destroyed, and tools were stolen. Instead of building a high fence, the members decided to open the garden to the public every day. Since then, the problem has almost disappeared, because so many people are around, and they feel that the garden belongs to them.

What about the money? The garden is run entirely by volunteers, and it gets by with very little. The plot fees pay for seeds, tools and insurance. There's an annual fair in September, which raises about two thousand pounds, with stalls selling plants, jam and cakes. And last year the garden won a regional award, which came with a prize of five thousand pounds, and that paid for the new greenhouse.

Now, how can you get involved if you live nearby? Maria says that anyone is welcome to join the shared work sessions, which take place on Tuesday evenings and Saturday mornings. You don't need to be an experienced gardener, and tools are provided. If you'd like to rent your own plot, you can sign up for the waiting list through the garden's website, and the fee for a standard plot is thirty pounds a year. For a larger plot, it's fifty.

I'd like to end with something Maria said which I found rather touching. She said that when they started, they thought they were creating a garden, but in fact they'd created a community. People who had lived in the same street for twenty years and never spoken now meet each other every week. And I think that's an excellent illustration of what this programme is about.

That's all for this week. Next time, we'll visit a repair café in the north of the city, where volunteers fix broken toasters, bicycles and clothes instead of throwing them away. Until then, thanks for listening, and goodbye."""

S3 = """Prof Reid: Come in, Sam, Lena. Please sit down. I've looked at your proposal for the group presentation on the marketing plan for the café. Before we start, how's the group working together?
Lena: Quite well, I think. There are four of us, and we've split the tasks. Sam and I are in charge of the market research.
Sam: It's been more time-consuming than I expected, though. We've interviewed fifty customers outside the café, and we're still analysing the answers.
Prof Reid: Fifty is a good sample for this kind of project. What have you learned so far?
Lena: The main thing is that most customers come from the offices nearby, and they come at lunchtime. The café is almost empty in the mid-afternoon and at weekends.
Sam: Also, the younger customers, those under thirty, say the café is too expensive, while the older ones complain about the music being too loud.
Prof Reid: Interesting. Now, what suggestions have you come up with for improving business?
Lena: We have six ideas. The first is a loyalty card, where customers get a free coffee after ten purchases.
Prof Reid: That's a well-established technique, and it works quite well for cafés, since it's cheap to run. I'd say it's a sensible idea, but you should find out what your competitors offer.
Sam: The second is an afternoon discount, for example, twenty per cent off between two and four.
Prof Reid: That could be effective, because it addresses the problem of the quiet period. But you need to calculate whether the extra customers would cover the lost income. It could be risky if the discount is too large.
Lena: The third idea was to extend the opening hours until ten at night, to attract people after work.
Prof Reid: I'm not convinced. The area is mostly offices, and it's likely to be deserted in the evening. The extra staff costs would probably be higher than the extra income.
Sam: That's what I thought, too. Number four is live music on Friday evenings.
Prof Reid: That sounds like a fun idea, but it conflicts with what you said about customers who dislike loud music. It would also need a licence, and that takes time to obtain. I'd leave it out of this plan.
Lena: The fifth suggestion is a delivery service for offices nearby, using bicycles.
Prof Reid: Now, that is promising. It's environmentally friendly, it's cheap to set up, and it connects directly to your research, because customers are workers who are short of time. I'd develop that one in more detail.
Sam: And the last is a social media campaign, with photos of the food, and a competition to win a free lunch.
Prof Reid: That's a good, low-cost way of reaching younger customers. Just make sure that somebody in the team is responsible for updating it regularly. A page that hasn't been updated for months looks worse than no page at all.
Lena: We'll do that. How should we present all of this? We only have fifteen minutes.
Prof Reid: Don't try to cover six ideas. I suggest you choose the three strongest, and give each of them about three minutes. Use the remaining time for the introduction and the conclusion.
Sam: So that would be the loyalty card, the delivery service and the social media campaign.
Prof Reid: That seems a good combination, as each one addresses a different group of customers. And the afternoon discount?
Lena: We could mention it as a possible later development.
Prof Reid: That's a good solution. One more thing. Your slides at the moment have a lot of text. You should use pictures and short phrases, and explain the details in your own words.
Sam: We'll redo them this weekend. Should we send you the new version?
Prof Reid: Please do, by Monday at the latest. And practise the presentation aloud, at least twice, so that you know how long it takes.
Lena: We will. Thank you, Professor Reid.
Prof Reid: You're welcome. Good luck."""

S4 = """Good afternoon, everyone. Today's lecture is on a problem that has only come to public attention in the last two decades, but which is now recognised as one of the most widespread forms of pollution on Earth: microplastics. I'll explain what they are, where they come from, what harm they may be doing, and what can be done.

First, a definition. Microplastics are pieces of plastic that are smaller than five millimetres, about the size of a sesame seed. Some are even smaller than that, and these are called nanoplastics, which can only be seen using a powerful microscope. Scientists usually divide microplastics into two categories. Primary microplastics are manufactured at that size, for instance the tiny beads that were once added to face scrubs and toothpaste. Secondary microplastics are produced when larger objects, such as bottles, bags and fishing nets, break down gradually under the influence of sunlight and waves.

The scale of the problem is difficult to imagine. A study published a few years ago estimated that there are over fifty trillion particles floating on the surface of the oceans, and that is only a fraction of the total, because most plastic sinks to the sea floor. Microplastics have been found in the deepest ocean trench, the Mariana Trench, as well as in Arctic ice, and even on the summit of Mount Everest.

So where do they come from? Many people assume that the largest source is plastic waste thrown into the sea, but research indicates that other sources are equally important. The first is clothing. When we wash synthetic fabrics, such as polyester and nylon, thousands of tiny fibres are released, and these pass through the filters at the water treatment plants and flow into rivers. A single washing load can release hundreds of thousands of fibres. The second major source is car tyres. As a tyre wears down, it produces fine particles of rubber, which are carried by the rain into drains and streams. In some countries, this is estimated to be the single biggest contributor. The third is the paint used on roads, buildings and boats, which gradually flakes off.

What are the effects? On marine animals, the evidence is fairly clear. Many species, from tiny zooplankton to seabirds and turtles, mistake plastic particles for food. The plastic fills their stomachs, which makes them feel full, so they eat less, and over time they become weaker. In laboratory experiments, fish exposed to microplastics have shown changes in behaviour and a reduced ability to reproduce. In addition, plastic particles can absorb harmful chemicals from the water, which means they may carry these substances up the food chain.

Whether microplastics are harmful to humans is much less certain. They have been found in drinking water, in salt, in seafood, and even in human blood and placentas. Some researchers believe that they might cause inflammation, or that they might carry toxic substances into the body. But at present there is no firm evidence of serious damage to human health, and many scientists emphasise that more research is needed before any conclusions can be drawn. I think it is important to keep this distinction in mind: the presence of microplastics in our bodies is a fact, but the consequences are still unknown.

Now, what can be done? Some countries have banned the use of microbeads in cosmetics, and that has proved to be effective, because it was relatively easy to substitute natural materials. Another approach is to fit filters to washing machines, which can capture most of the fibres. France has recently required that all new machines should have one. At the level of the individual, we can choose clothes made of natural fibres, wash them less often, and at lower temperatures, since heat increases the release of fibres.

Researchers are also looking for ways of cleaning up the oceans, but I should say that most experts are sceptical. Once plastic has broken down into particles so small, it is practically impossible to remove them without harming the plankton. The consensus is that the most effective strategy is to prevent plastic from entering the environment in the first place, by reducing the use of single-use items, improving recycling and redesigning products.

To conclude, microplastics are a good example of a problem that is invisible but everywhere. In next week's lecture, I'll look at the role of international agreements, such as the treaty on plastic pollution which is currently being negotiated. Please bring your notes on today's session and read the case study on tyres that's on the website."""

IDEAS = [("A", "a good low-cost idea"), ("B", "needs more calculation first"), ("C", "not suitable for this café"),
         ("D", "should be developed in detail"), ("E", "should be left out of this plan")]
OPT5 = lambda *t: list(zip("ABCDE", t))

PARTS = [
    {"title": "Section 1: Animal shelter volunteering", "title_mn": "1-р хэсэг: Амьтдын хоргодох байранд сайн дурын ажил", "minutes": 8, "transcript": S1,
     "voices": {"Coordinator": "en-GB-Chirp3-HD-Leda", "Caller": "en-GB-Chirp3-HD-Charon"},
     "instructions": "Questions 1-10: Complete the volunteer application form. Write ONE WORD AND/OR A NUMBER for each answer.",
     "instructions_mn": "1-10: Сайн дурын ажлын өргөдлийн маягтыг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ба/эсвэл ТОО бичнэ.",
     "questions": [
         gap(0, "Surname: ______", ["reyes"], "Spelled out."),
         gap(0, "Phone: 07814 329 ______", ["650", "six five oh"], "Read out in groups."),
         gap(0, "Previous experience: two years at a children's summer ______", ["camp"], "Not with animals."),
         gap(0, "Owns a dog: a spaniel called ______", ["biscuit"], "His own dog."),
         gap(0, "Day: ______ morning", ["saturday"], "Free all day; Wednesdays are not possible."),
         gap(0, "Shift time: from 8 a.m. to ______ noon", ["12", "twelve"], "Morning shift."),
         gap(0, "Training session: Saturday ______ March at 10 a.m.", ["16", "16th", "sixteenth", "sixteen"], "The 14th was a mistake."),
         gap(0, "Wear old clothes and strong ______ (preferably boots)", ["shoes", "boots"], "The kennel floor is wet."),
         gap(0, "Supervisor: Mr ______", ["adebayo"], "Senior animal carer."),
         gap(0, "Getting there: leave a ______ in the shed by the main gate", ["bike", "bicycle"], "He will cycle."),
     ]},
    {"title": "Section 2: Community garden radio programme", "title_mn": "2-р хэсэг: Нийтийн цэцэрлэгийн тухай радио нэвтрүүлэг", "minutes": 8, "transcript": S2,
     "voices": {"Presenter": "en-GB-Chirp3-HD-Orus"},
     "instructions": "Questions 11-15: Choose the correct letter, A, B or C.  Questions 16-20: Complete the notes. Write ONE WORD AND/OR A NUMBER for each answer.",
     "instructions_mn": "11-15: Зөв үсгийг сонгоно уу.  16-20: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ба/эсвэл ТОО бичнэ.",
     "questions": [
         mcq(0, "How much does the garden pay the council for the land each year?", [("A", "nothing"), ("B", "£1"), ("C", "£30")], "B", "One pound a year."),
         mcq(0, "The waiting list for plots is", [("A", "eight months long"), ("B", "six months long"), ("C", "closed")], "A", "About eight months."),
         mcq(0, "Maria says the main benefit of the school programme is that children", [("A", "learn to cook"), ("B", "are more willing to try vegetables"), ("C", "sell what they grow")], "B", "Teachers report it."),
         mcq(0, "What problem did the water tank solve?", [("A", "vandalism"), ("B", "lack of water"), ("C", "flooding")], "B", "Drought in the first two summers."),
         mcq(0, "How did the members deal with vandalism?", [("A", "They built a high fence."), ("B", "They hired a guard."), ("C", "They opened the garden to the public every day.")], "C", "More people around."),
         gap(0, "The annual fair in ______ raises about £2,000.", ["september"], "Stalls selling plants, jam and cakes."),
         gap(0, "The prize of £5,000 paid for a new ______.", ["greenhouse"], "Regional award."),
         gap(0, "Shared work sessions are held on Tuesday evenings and Saturday ______.", ["mornings", "morning"], "Open to anyone."),
         gap(0, "A standard plot costs £______ a year.", ["30", "thirty"], "£50 for a larger plot."),
         gap(0, "The next programme will visit a repair ______ in the north of the city.", ["cafe", "café"], "Volunteers fix broken things."),
     ]},
    {"title": "Section 3: Marketing presentation tutorial", "title_mn": "3-р хэсэг: Маркетингийн илтгэлийн зөвлөгөө", "minutes": 7, "transcript": S3,
     "voices": {"Prof Reid": "en-AU-Chirp3-HD-Orus", "Sam": "en-GB-Chirp3-HD-Fenrir", "Lena": "en-GB-Chirp3-HD-Zephyr"},
     "instructions": "Questions 21-22 and 23-24: Choose TWO letters, A-E for each pair.  Questions 25-30: What does Professor Reid think about each of the students' ideas? Choose SIX answers from the box and write the correct letter, A-E.",
     "instructions_mn": "21-24: Хос тус бүрээс хоёр үсгийг (A-E) сонгоно уу.  25-30: Оюутнуудын санаа бүрийг профессор Рейд хэрхэн үнэлсэн бэ? Зөв үсгийг (A-E) сонгоно уу.",
     "questions": [
         *multi(0, "n8", "Which TWO things have the students found out about the café's customers?",
                OPT5("Most customers work nearby.", "Most customers are students.", "The café is quiet in the mid-afternoon.", "Most customers come in the evening.", "Customers want a bigger menu."), "AC",
                "Office workers at lunchtime; empty mid-afternoon and weekends."),
         *multi(0, "n9", "Which TWO complaints from customers are mentioned?",
                OPT5("The prices are too high for younger people.", "The service is too slow.", "The music is too loud for older people.", "The seats are uncomfortable.", "The café is too small."), "AC",
                "Under-thirties: too expensive; older customers: loud music."),
         ending(0, "Loyalty card", IDEAS, "A", "Cheap to run, but check the competitors."),
         ending(0, "Afternoon discount", IDEAS, "B", "Calculate whether extra customers cover lost income."),
         ending(0, "Opening until 10 p.m.", IDEAS, "C", "Offices are deserted in the evening."),
         ending(0, "Live music on Friday evenings", IDEAS, "E", "Conflicts with research; needs a licence."),
         ending(0, "Delivery service by bicycle", IDEAS, "D", "Promising: environmentally friendly and cheap."),
         ending(0, "Social media campaign", IDEAS, "A", "A good, low-cost way of reaching younger customers."),
     ]},
    {"title": "Section 4: Lecture on microplastics", "title_mn": "4-р хэсэг: Микропластикийн тухай лекц", "minutes": 7, "transcript": S4,
     "voices": {"Lecturer": "en-AU-Chirp3-HD-Kore"},
     "instructions": "Questions 31-40: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "31-40: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         gap(0, "Microplastics are pieces of plastic smaller than five ______.", ["millimetres", "millimeters", "millimetre", "mm"], "About the size of a sesame seed."),
         gap(0, "The beads once added to face scrubs are an example of ______ microplastics.", ["primary"], "Manufactured at that size."),
         gap(0, "Microplastics have been found on the summit of Mount ______.", ["everest"], "Also in Arctic ice."),
         gap(0, "Washing synthetic clothes releases tiny ______.", ["fibres", "fibers", "fibre"], "Polyester and nylon."),
         gap(0, "Particles from car ______ are carried into drains by rain.", ["tyres", "tires", "tyre", "tire"], "In some countries the biggest source."),
         gap(0, "Animals eat the plastic and feel ______, so they eat less.", ["full"], "Mistaking plastic for food."),
         gap(0, "Plastic particles can absorb harmful ______ from the water.", ["chemicals"], "And carry them up the food chain."),
         gap(0, "For humans, there is no firm evidence of serious damage to ______.", ["health"], "More research is needed."),
         gap(0, "Washing machines in France must now have a ______.", ["filter"], "Captures most fibres."),
         gap(0, "Experts say the best strategy is to ______ plastic entering the environment.", ["prevent", "stop"], "Reduce single-use items."),
     ]},
]
