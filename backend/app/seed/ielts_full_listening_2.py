"""Full-length Listening, set 2 (original script, ~3,000 words, 40 questions).

Voices: S1 Agent (female) + Customer (male); S2 Curator (female, Australian); S3 Anna (female), Tom (male), Dr Mills (female, British);
S4 Lecturer (male, Australian)."""
from app.seed.ielts_full_reading import ending
from app.seed.ielts_tests_data import gap, mcq, multi

N = 2

S1 = """Agent: Good afternoon, Willowmere Lodges, bookings. How can I help you?
Customer: Hello. I'd like to book a cabin for a long weekend in July, if you have anything left.
Agent: Certainly. We're quite busy in the summer, but let me have a look. Could I start with your surname?
Customer: It's Okafor. That's O, K, A, F, O, R.
Agent: Thank you, Mr Okafor. And what's your address, please?
Customer: Fourteen Marlow Road, in Bristol.
Agent: Marlow, is that M, A, R, L, O, W?
Customer: That's right.
Agent: Lovely. Now, which weekend were you thinking of? Our arrival day is always a Friday.
Customer: I was hoping for the twelfth of July.
Agent: Ah, I'm afraid the twelfth is fully booked. There's a school group staying that week. The nineteenth is free, though, and so is the twenty-sixth.
Customer: The twenty-sixth is a bit late for us, because my sister is getting married on the first of August and we'll be busy preparing. Let's go for the nineteenth.
Agent: The nineteenth, that's fine. And how long would you like to stay? Most people take three nights, leaving on the Monday.
Customer: We'd like four nights if possible, so we'd leave on the Tuesday. I can take the Monday off work.
Agent: That's no problem at all. Four nights, then. Now, which type of accommodation would you like? We have lodges, which are the larger ones with a hot tub, and we have cabins, which are smaller and a bit more traditional. We also have a few static caravans near the entrance.
Customer: We stayed in a lodge once and it was far too big for us. I think a cabin would suit us better. We don't need a hot tub.
Agent: Good choice, the cabins are very peaceful. How many people will be staying?
Customer: Four adults and two children. My son is eight and my daughter is just three.
Agent: In that case I'd suggest the two-bedroom cabin, which has a sofa bed as well. It sleeps six, so you'll be fine.
Customer: That sounds perfect. And how much is that?
Agent: In July the price is ninety-five pounds a night. It was eighty-five in June, but the school holidays push it up. That price includes heating, bed linen and towels.
Customer: Ninety-five, all right. What about the rest of the facilities? Are there any activities on the site?
Agent: Yes, there's a small lake, and you can hire a rowing boat for the day. There's also fishing, but you need to bring your own equipment. We don't hire out fishing rods any more, I'm afraid.
Customer: That's fine, my brother-in-law has plenty. We'll probably take a boat out for an afternoon, though. How much is it?
Agent: It's fifteen pounds for half a day, and you can pay for that when you arrive.
Customer: Good. I'll let the children decide whether they want to do that or not.
Agent: Now, because it's a busy period we do ask for a deposit when you book. It's usually twenty per cent of the total cost.
Customer: Twenty per cent, no problem.
Agent: Actually, sorry, I've just looked at the notes, and for the summer weeks it's twenty-five per cent. The twenty is for the rest of the year.
Customer: Twenty-five, then. Can I pay by card now?
Agent: You can, but you'd be better off paying through our secure website, which I can email you a link for. I can't take payment details over the phone for security reasons.
Customer: That's fine. Oh, and one more thing. Could you put a cot in the cabin for my daughter? She's not used to sleeping in a normal bed yet, and she's rather small.
Agent: Of course. We have travel cots, and there's no charge for them. I'll make a note of that on your booking.
Customer: Thank you. And what time can we arrive on the Friday?
Agent: You can check in from three o'clock, and the office closes at six. If you're going to be late, just call the number on the confirmation email.
Customer: Excellent. I think that's everything. Could you send the confirmation to my email address?
Agent: Certainly. Could you spell it for me?
Customer: Yes, it's okafor dot family at greenpost dot com.
Agent: Thank you very much, Mr Okafor. You'll have the email within the hour. We look forward to seeing you in July.
Customer: Thanks very much. Goodbye.
Agent: Goodbye."""

S2 = """Good morning, everyone, and welcome to the Riverside Museum of Industry. My name's Catherine, and I'm one of the curators here. Before you start exploring on your own, I'd like to give you a quick introduction to the building and to what you'll find inside, because a few things have changed since the museum reopened last spring.

Let me start with the history of the place. The building you're standing in was originally a cotton mill, opened in eighteen forty-two. At its busiest it employed about nine hundred workers, many of them women and children, and the machines ran fourteen hours a day. The mill closed in nineteen sixty-eight, after cheaper imported cloth made it impossible to compete. For almost twenty years the building stood empty, and there was a real danger that it would be pulled down to make way for a car park. It was saved by a local campaign, led by former mill workers, and the museum opened in nineteen ninety. Last year we spent two years and quite a lot of money on a complete renovation, mainly to make the building accessible to everybody.

So, what's new? The biggest change is the lift. Previously, visitors who couldn't manage the stairs were unable to see the top floor, which is a shame, because that's where our oldest machines are. The new glass lift, at the end of this hall, now stops at all four floors, and there's a ramp at the main entrance as well. If you'd like a wheelchair or a folding stool, you can borrow either free of charge from the information desk, and you don't even have to leave a deposit. The only thing we do ask for is some identification.

The second change is the café. It used to be in the basement, and many people said they never found it. We've now moved it to the ground floor, next to the shop, with windows overlooking the river. It serves hot meals until three o'clock, and sandwiches and cakes until closing time. I should say that the shop is now cashless, so please don't come looking for notes and coins. Cards and phones are fine.

Now, about the galleries themselves. On the ground floor you'll find the Power Gallery, which is dominated by our enormous steam engine. It was built in eighteen ninety and it's still in working order. We run it on the first Sunday of every month, when it's fired up for visitors, and that's always a very popular event. If you want to see it in action, it's best to book a place in advance, as space around the engine is limited.

On the first floor is the Textile Gallery. This is the heart of the museum, and I think it's the one that visitors enjoy the most. There are twelve looms, and our volunteers, many of whom actually worked in mills, demonstrate how they operate. You can try your hand at weaving a small piece of cloth to take home, and children can sort and dye wool in the activity corner. The noise is quite incredible, so I'd recommend you take the ear defenders which are available at the entrance, especially if you're bringing very young children.

Up on the second floor is the Workers' Lives Gallery. Instead of machines, this gallery uses recorded voices, photographs and recreated rooms to tell the story of the people who lived in the streets around the mill. One of the rooms is a typical kitchen from nineteen thirty, where visitors can listen to a family discussing the day's events. It's a quieter gallery than the others, and many people find it the most moving. We've also added a new display this year about the strike of nineteen twenty-six.

Finally, on the third floor, there's the Inventors' Gallery. It's a hands-on space designed for school groups and families, where you can build a simple circuit, test a model bridge, or design your own paper aeroplane. The gallery is open to the general public at weekends, but on weekdays during term time it's reserved for school visits. So if you're hoping to visit it during the week, you'll need to ask at the desk whether it's free.

A couple of practical points before I finish. First, photography is welcome throughout the museum, but please don't use a flash in the Workers' Lives Gallery, because it damages the old photographs. Second, our guided tours start every hour from the information desk, and there's no extra charge for them, although they do fill up quickly, so don't leave it too late. Finally, if you need to leave bags or coats, there are lockers by the entrance, which take a one-pound coin that you get back afterwards.

If you have any questions, I'll be at the desk for the next ten minutes. Otherwise, I hope you enjoy your visit. Thank you."""

S3 = """Dr Mills: Come in, both of you. Anna, Tom, how's the research project going? You've got your presentation next Friday, haven't you?
Anna: Yes, and that's partly why we wanted to see you. We've collected our data on how background music affects memory, but we're not sure how to present it.
Tom: We didn't have a lot of time to set things up, so we ended up using only forty participants, instead of the sixty we planned.
Dr Mills: That's a reasonable number for a student project. Remind me how you divided them.
Anna: We split them into two groups of twenty. One group learned a list of thirty words in silence, and the other learned the same list with classical music playing quietly. Then they all wrote down as many words as they could remember.
Tom: We expected the silent group to do better, because most of the research we read said that music is distracting.
Dr Mills: And did they?
Tom: Well, that's the odd thing. The music group remembered slightly more words, on average twenty-one compared with nineteen, but the difference is so small that it might just be chance.
Anna: I think it's still interesting, though. Perhaps the music relaxed them and made them less nervous about the test.
Dr Mills: That's a possibility, Anna, but I'd be careful about claiming it, because you didn't measure anxiety. Why not mention it as a suggestion for future research?
Anna: Okay, I'll do that. We're a bit worried about the method, actually. Tom, you wanted to tell her about the problem with the volunteers.
Tom: Yes. Most of our participants were first-year psychology students, because we recruited them in the lecture hall. So they're all about nineteen, and they probably know how these experiments work.
Dr Mills: That's a common limitation, and an important one. You should discuss it honestly in your report. Is there anything you could have done differently?
Anna: We could have advertised on the noticeboards in other departments, so that we had students studying engineering or art, for example.
Tom: I'd have preferred to test some older people, too. My grandmother would have volunteered if we'd asked her.
Dr Mills: Well, that's something for the next time. Now, what about the way you scored the answers? Did you count spelling mistakes?
Anna: At first we did, but then we realised that it was unfair, so we only counted a word if it could be recognised. Tom did the scoring and I checked half of the papers myself.
Dr Mills: Good. Having a second person check is excellent practice. Now, let's talk about the presentation. How are you planning to start?
Tom: I wanted to begin with a short recording of the music we used and ask the audience to guess what we were testing.
Anna: I think that's too risky. If the sound system doesn't work, we'll lose a minute or two. I'd prefer to start with a question, such as: do you study with music on?
Dr Mills: I like Anna's idea, because everybody has an opinion about it, and it gets the audience involved immediately. You could play the music later, as a demonstration, if the equipment is working.
Tom: Okay, that makes sense. What about the results? Should we show them in a table?
Dr Mills: A bar chart would be much clearer for a presentation. Tables are better in the written report, where people have time to read the numbers.
Anna: I'll make the chart tonight. Should we say how we selected the music?
Dr Mills: Definitely. Explain that you chose pieces without words, because lyrics would have interfered with reading. It shows you've thought about the design.
Tom: Right. And how long should we speak for? The instructions say fifteen minutes, but the other groups are saying twelve.
Dr Mills: Fifteen minutes in total, including questions, so you should plan for about twelve. And remember that you are marked on how well you work as a team, so share the speaking equally.
Anna: We will. Tom's going to introduce the background, and I'll present the results.
Tom: And then we'll do the conclusions together.
Dr Mills: Perfect. One last thing: send me your slides by Wednesday evening, and I'll give you some feedback on Thursday morning.
Anna: Thank you so much, Dr Mills. That's really helpful.
Tom: Yes, thanks a lot. We'll see you on Thursday."""

S4 = """Today I'd like to talk about something that most of us use every single day without thinking about it, and that is glass. Specifically, I want to look at how glass-making developed, why it was so important for the progress of science, and what the future might hold for this very ordinary, very remarkable material.

Let me begin with the basic definition. Glass is made mostly from sand, which is chemically silica, together with two other ingredients: soda, which lowers the temperature at which the sand melts, and lime, which stops the finished glass from dissolving in water. If you heat this mixture to around fifteen hundred degrees Celsius, it melts into a thick liquid, and when it cools quickly it hardens without forming crystals. This disordered structure is what makes glass transparent.

We know that glass occurs naturally. When lightning strikes sand, or when a volcano erupts, the heat can produce small pieces of natural glass. One of the best known is obsidian, a black volcanic glass, which early peoples used to make knives and arrowheads. But the earliest manufactured glass dates from about three and a half thousand years ago, in Mesopotamia and Egypt. At first it was used only for beads and small decorative objects, and it was extremely valuable, almost as precious as gemstones.

The first major technical breakthrough came around the first century BC, probably on the Syrian coast, with the invention of glassblowing. A craftsman would collect a blob of molten glass on the end of a long metal tube and blow into it, shaping the bubble into a bottle or a cup. This made glass cheap and quick to produce, and within a few decades it had spread across the whole Roman Empire. Ordinary people could now afford glass containers, and archaeologists have found them in nearly every Roman town.

After the Roman Empire collapsed, the centre of glass-making moved to Venice, and in the thirteenth century the glassmakers were ordered to move to the island of Murano, officially because of the risk of fire. In reality the authorities wanted to protect their trade secrets, and the glassmakers were not allowed to leave the republic. In Murano they developed a very clear glass called cristallo, which became famous across Europe, and this was the glass used for the first mirrors.

Now, why did glass matter so much for science? The answer is lenses. In the late sixteenth century, spectacle makers in the Netherlands discovered that by combining two lenses they could make distant objects appear nearer. That was the telescope. Galileo built his own version in sixteen-oh-nine and used it to observe the moons of Jupiter, which changed our understanding of the solar system. At about the same time, lenses were also used to make the first microscopes, which allowed Robert Hooke and others to discover that living things are made up of cells. Without good glass, there would have been no modern astronomy and no biology as we know it.

In the nineteenth century, the industrial revolution brought mass production. Sheet glass could be made in large, flat panels, and this led to a completely new type of architecture. The best-known example is the Crystal Palace, built in London in eighteen fifty-one for the Great Exhibition. It was made of nearly a million square feet of glass, and it was assembled in only a few months, because all of the parts were standardised.

The most important modern invention was float glass, developed in the nineteen fifties by a British engineer, Alastair Pilkington. In this process, molten glass is poured onto a bath of liquid tin, where it spreads out and forms a perfectly flat surface. Almost all the windows we use today are produced in this way, and it was a significant improvement on earlier methods, which required the glass to be ground and polished.

So what about the future? Researchers are currently working on glass that can change from clear to dark at the touch of a button, which would reduce the need for air conditioning in buildings. Others are developing glass that generates electricity from sunlight, so that office windows might one day power the building itself. And then there's the problem of recycling. Glass can be recycled indefinitely without losing quality, but in many countries less than half of all bottles are collected. Increasing this proportion would save a great deal of energy, since making new glass from recycled material uses about a quarter less energy than starting from raw materials.

To summarise, glass has been a partner in human progress for thousands of years. In the next lecture, we'll turn to metals, and look at how the discovery of bronze changed ancient societies. Please read the first chapter of your handout before then."""

AREAS = [("A", "uses recorded voices"), ("B", "needs a place booked in advance"), ("C", "is open to the public only at weekends"),
         ("D", "is better with ear protection"), ("E", "needs identification"), ("F", "is for children only")]
WHO = [("A", "Anna"), ("B", "Tom"), ("C", "Both Anna and Tom")]
OPT5 = lambda *t: list(zip("ABCDE", t))

PARTS = [
    {"title": "Section 1: Booking a holiday cabin", "title_mn": "1-р хэсэг: Амралтын байшин захиалах", "minutes": 8, "transcript": S1,
     "voices": {"Agent": "en-GB-Chirp3-HD-Zephyr", "Customer": "en-GB-Chirp3-HD-Fenrir"},
     "instructions": "Questions 1-10: Complete the booking form. Write ONE WORD AND/OR A NUMBER for each answer.",
     "instructions_mn": "1-10: Захиалгын маягтыг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ба/эсвэл ТОО бичнэ.",
     "questions": [
         gap(0, "Surname: ______", ["okafor"], "Spelled out letter by letter."),
         gap(0, "Address: 14 ______ Road, Bristol", ["marlow"], "Spelled out."),
         gap(0, "Arrival date: Friday ______ July", ["19", "19th", "nineteenth", "nineteen"], "The 12th is full, the 26th is too late."),
         gap(0, "Number of nights: ______", ["4", "four"], "Three is the usual; he asks for four."),
         gap(0, "Accommodation: two-bedroom ______", ["cabin"], "He rejects a lodge."),
         gap(0, "Guests: four adults and ______ children", ["2", "two"], "A boy of eight and a girl of three."),
         gap(0, "Price per night: £______", ["95", "ninety-five", "ninety five"], "June is £85, July is £95."),
         gap(0, "Extra activity: hire of a ______ (half day £15)", ["boat", "rowing boat"], "Fishing rods are not hired out."),
         gap(0, "Deposit: ______ % of the total", ["25", "twenty-five", "twenty five"], "Summer rate, not 20."),
         gap(0, "Request: a ______ for the daughter", ["cot", "travel cot"], "Free of charge."),
     ]},
    {"title": "Section 2: Museum of Industry introduction", "title_mn": "2-р хэсэг: Үйлдвэрлэлийн музейн танилцуулга", "minutes": 8, "transcript": S2,
     "voices": {"Curator": "en-AU-Chirp3-HD-Aoede"},
     "instructions": "Questions 11-16: Choose the correct letter, A, B or C.  Questions 17-20: What can visitors do in each gallery? Choose FOUR answers from the box and write the correct letter, A-F.",
     "instructions_mn": "11-16: Зөв үсгийг (A, B эсвэл C) сонгоно уу.  17-20: Үзмэрийн танхим бүрт зочид юу хийж болох вэ? Хайрцгаас дөрвөн хариулт сонгож A-F үсгийг бичнэ үү.",
     "questions": [
         mcq(0, "The mill closed because", [("A", "the owners ran out of workers"), ("B", "it could not compete with cheap imports"), ("C", "the building was unsafe")], "B", "Cheaper imported cloth."),
         mcq(0, "The building was saved from demolition by", [("A", "the city council"), ("B", "a company that wanted a car park"), ("C", "a campaign led by former workers")], "C", "A local campaign."),
         mcq(0, "What is the main improvement made during the renovation?", [("A", "a new glass lift"), ("B", "a larger car park"), ("C", "an extra floor")], "A", "The lift stops at all four floors."),
         mcq(0, "To borrow a wheelchair, visitors must", [("A", "pay a small deposit"), ("B", "show identification"), ("C", "book a day in advance")], "B", "No deposit, only identification."),
         mcq(0, "The café has been moved to the", [("A", "basement"), ("B", "top floor"), ("C", "ground floor")], "C", "Next to the shop."),
         mcq(0, "The shop no longer accepts", [("A", "cards"), ("B", "cash"), ("C", "mobile phones")], "B", "It is now cashless."),
         ending(0, "Power Gallery (steam engine)", AREAS, "B", "Book a place for the monthly demonstration."),
         ending(0, "Textile Gallery", AREAS, "D", "Ear defenders are recommended."),
         ending(0, "Workers' Lives Gallery", AREAS, "A", "Recorded voices, photographs and recreated rooms."),
         ending(0, "Inventors' Gallery", AREAS, "C", "Weekends only for the general public."),
     ]},
    {"title": "Section 3: Psychology project discussion", "title_mn": "3-р хэсэг: Сэтгэл судлалын төслийн хэлэлцүүлэг", "minutes": 7, "transcript": S3,
     "voices": {"Dr Mills": "en-GB-Chirp3-HD-Leda", "Anna": "en-GB-Chirp3-HD-Zephyr", "Tom": "en-GB-Chirp3-HD-Orus"},
     "instructions": "Questions 21-23: Choose the correct letter, A, B or C.  Questions 24-25: Choose TWO letters, A-E.  Questions 26-30: Who suggests each of the following? Write A for Anna, B for Tom or C for both.",
     "instructions_mn": "21-23: Зөв үсгийг сонгоно уу.  24-25: Хоёр үсгийг (A-E) сонгоно уу.  26-30: Дараах санааг хэн гаргасан бэ? Анна бол A, Том бол B, хоёулаа бол C.",
     "questions": [
         mcq(0, "How many participants took part in the experiment?", [("A", "20"), ("B", "40"), ("C", "60")], "B", "Forty instead of the planned sixty."),
         mcq(0, "What was the difference between the two groups' scores?", [("A", "Silence was clearly better."), ("B", "Music was clearly better."), ("C", "It was too small to be sure of.")], "C", "21 against 19, perhaps chance."),
         mcq(0, "Dr Mills advises the students to describe the anxiety idea as", [("A", "a result of the study"), ("B", "a suggestion for future research"), ("C", "an error in the method")], "B", "They did not measure anxiety."),
         *multi(0, "n5", "Which TWO limitations of their sample do the students mention?",
                OPT5("The participants were nearly all the same age.", "Too few participants were men.", "Most studied psychology.", "Many of them did not finish.", "They were paid to take part."), "AC",
                "First-year psychology students of about nineteen."),
         ending(0, "Advertise in other departments", WHO, "A", "Anna."),
         ending(0, "Test some older volunteers", WHO, "B", "Tom, thinking of his grandmother."),
         ending(0, "Begin the presentation with a question", WHO, "A", "Anna's idea, supported by Dr Mills."),
         ending(0, "Show the results in a bar chart", WHO, "A", "Dr Mills proposed it; Anna agrees to make it."),
         ending(0, "Share the speaking equally", WHO, "C", "Both agree."),
     ]},
    {"title": "Section 4: Lecture on the history of glass", "title_mn": "4-р хэсэг: Шилний түүхийн тухай лекц", "minutes": 7, "transcript": S4,
     "voices": {"Lecturer": "en-AU-Chirp3-HD-Charon"},
     "instructions": "Questions 31-40: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "31-40: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         gap(0, "Glass is made from sand, soda and ______.", ["lime"], "It stops glass dissolving in water."),
         gap(0, "A black volcanic glass called ______ was used by early peoples for knives.", ["obsidian"], "Natural glass."),
         gap(0, "The earliest glass was used for ______ and small decorative objects.", ["beads"], "Very valuable, like gemstones."),
         gap(0, "Glassblowing made glass cheap and it spread across the ______ Empire.", ["roman"], "First century BC."),
         gap(0, "Venetian glassmakers were moved to Murano to protect trade ______.", ["secrets"], "Officially because of fire."),
         gap(0, "The clear glass made in Murano was called ______.", ["cristallo"], "Used for the first mirrors."),
         gap(0, "Galileo used a telescope to observe the ______ of Jupiter.", ["moons"], "Sixteen-oh-nine."),
         gap(0, "Early microscopes helped scientists discover that living things are made of ______.", ["cells"], "Robert Hooke."),
         gap(0, "The ______ Palace was built of glass for the Great Exhibition.", ["crystal"], "London, 1851."),
         gap(0, "In the float glass process, the molten glass is poured onto liquid ______.", ["tin"], "Alastair Pilkington."),
     ]},
]
