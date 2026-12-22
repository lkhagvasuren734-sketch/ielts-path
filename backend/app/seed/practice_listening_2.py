"""IELTS Practice, Practice Test 2: Listening (original script, 40 questions).

Voices: S1 Assistant (male, British) + Customer (female); S2 Manager (male, Australian); S3 Ellie (female), Marcus (male), Dr Boyd (female);
S4 Lecturer (male, British)."""
from app.seed.ielts_full_reading import ending
from app.seed.ielts_tests_data import gap, mcq

S1 = """Assistant: Good afternoon, Coastline Car Hire. How can I help you?
Customer: Hi. I'm coming to the island on holiday in July, and I'd like to rent a car for part of my stay.
Assistant: Certainly. Let me take some details. What's your name, please?
Customer: It's Amelia Thornbury. The surname is T, H, O, R, N, B, U, R, Y.
Assistant: Thank you. And when would you like the car?
Customer: We arrive on the third of July, but we're spending the first few days in the town, so we won't need it straight away. From the seventh, please, until the fourteenth.
Assistant: So that's one week, starting on the seventh of July. And would you like to collect it from the airport, or from our office at the harbour?
Customer: Which is cheaper?
Assistant: The price is the same, but there's usually a long queue at the airport.
Customer: Then the harbour, please. It's nearer our hotel anyway.
Assistant: Good. How many people will be travelling?
Customer: There are five of us. My husband and I, our two children, and my mother.
Assistant: In that case, I wouldn't recommend our smallest model. You'd fit in, but not with your suitcases. How about a family car? That's forty-two pounds a day.
Customer: OK. Is that an automatic?
Assistant: It's a manual, I'm afraid. The automatic ones are fifty-one pounds a day.
Customer: My husband hates changing gear, but it's only a week. We'll have the manual.
Assistant: Right, forty-two pounds a day. Now, do you need any extras? A child seat, for example?
Customer: Yes, we'll need one for my son, he's three. My daughter's ten, so she's all right. How much are they?
Assistant: They're free, but you have to reserve them. So that's one child seat. What about a satellite navigation system?
Customer: No, we'll just use our phones. But is it possible to hire a roof box? We'll have a lot of beach things.
Assistant: We don't have those, but we can lend you a cool box, which people find handy for picnics. There's no charge for that.
Customer: Oh, lovely. Yes, please.
Assistant: And who'll be driving?
Customer: Mostly my husband, but I'd like to be able to drive as well.
Assistant: A second driver is an extra five pounds a day. You'll both need to show your driving licence when you collect the car, and it has to be the original. We can't accept a photograph of it on your phone.
Customer: That's good to know. Do we need our passports too?
Assistant: Just one of you. And I should ask, have you both been driving for more than two years?
Customer: Oh yes, much longer than that.
Assistant: Good. Now, about fuel. We give you the car with a full tank, and you bring it back full. The nearest petrol station to us is on Mill Lane. It's about two minutes away, opposite the cinema.
Customer: Mill Lane. OK. And what's covered by the insurance?
Assistant: Everything's covered except damage to the tyres. A lot of our roads are quite rough, so we'd advise you to stay off the unmade tracks in the north of the island. If you do have a problem, there's an emergency number on the key ring, and somebody will answer it day or night.
Customer: Right. We were thinking of driving up to the lighthouse. Is the road all right?
Assistant: It is, yes, but it's narrow, and the car park there gets full by ten o'clock. If you want my advice, go to the north beach instead. It's just as pretty, and you'll find a wonderful little museum in the village, all about fishing. The children will love it, because they can climb on a real boat.
Customer: That sounds fun. I'll remember that.
Assistant: Now, to confirm the booking I'll need a payment of fifty pounds. The rest is paid when you collect the car.
Customer: Can I do that by card, over the phone?
Assistant: I'd rather send you a link, it's more secure. What's your email address?
Customer: It's amelia at bluepost dot com. That's blue, like the colour, and post, all one word.
Assistant: Lovely. I'll send that straight away. And if you need to cancel, you can do so up to forty-eight hours before, and you'll get all of your money back.
Customer: That's very fair. Thank you for your help.
Assistant: You're welcome. Enjoy your holiday."""

S2 = """Good evening, ladies and gentlemen, and thank you for coming to the community hall tonight. My name's Greg Sutton, and I'm the manager of the Old Harbour project. As you all know, work on the harbour began eighteen months ago, and I'm delighted to say that it will open to the public on the first of May. I'd like to tell you why we've done it, and then describe what you'll find there.

As many of you will remember, the harbour was once the centre of this town. Fishing boats came in every morning, and there was a market on the quay. When the fishing industry declined, the boats disappeared, and for the last twenty years the place has been more or less abandoned. There were several proposals for it. One company wanted to build luxury flats, and another suggested a shopping centre. The council turned both of them down, because when we asked local people what they wanted, the answer was very clear. They wanted a place that everybody could enjoy, without having to spend money.

The work has cost six million pounds. About a third of that has come from the council, and we've had some generous gifts from local businesses. But the largest part, just over half, was provided by the National Lottery, and we're extremely grateful for that.

It hasn't all been easy. We'd expected the old stone walls to be in a bad state, but in fact they were as solid as ever. What did delay us was a discovery. While we were digging near the old customs house, we came across the remains of a wooden ship, which turned out to be four hundred years old. Naturally, everything had to stop while the archaeologists did their work, and that's why we're opening in May and not last September, as we'd planned.

I'm sure you're wondering about traffic. There will be a small car park, but it's for disabled visitors only. We'd like everyone else to walk, cycle, or use the new bus service, the number nineteen, which will run every fifteen minutes from the railway station. The bus will be free for the first month, so do give it a try.

Now, let me tell you about the different buildings and what they're going to be used for.

Let's start with the customs house, which is the large white building that you see as you come in. A lot of people assumed we'd put the ship in there, but it's much too big. Instead, it's going to be used for teaching. The local college will run evening classes there, in things like boat building and painting, and anyone can sign up.

Next to it is the old ice store, where they used to keep the ice for packing the fish. It has no windows at all, so it was difficult to find a use for it. But for showing films, of course, that's ideal. There'll be a different one every weekend, mostly about the sea.

The long, low building on the other side is the rope works. This is where we're putting the ship. It'll take another two years to preserve the wood, but there's a glass wall, so that you'll be able to watch the experts while they're working on it.

Then there's the sail loft, up on the first floor, above the rope works. It's got wonderful light, so we've divided it into studios for artists. There are eight of them, and they've all been let already. The artists have agreed to open their doors to the public on the first Saturday of every month.

The fish market is the one with the green roof. I know that some of you were hoping we'd bring back the fish stalls, but there simply aren't enough boats any more. We've turned it into a covered play area for children, so that families have somewhere to go when it's raining.

And finally, the lighthouse at the end of the harbour wall. The stairs are too steep for us to let visitors go up, I'm afraid. But a wildlife group has asked if they can use the top floor to count sea birds, and they'll be sending live pictures from there to a screen by the entrance.

Before I finish, I'd like to ask for your help. We've got hardly any photographs of the harbour from before the nineteen sixties. If you've got any at home, or if your parents or grandparents have, please let us copy them. We'd also love to record the memories of anyone who worked there. My email address is on the leaflet. Thank you very much."""

S3 = """Ellie: Hi, Marcus. Have you got a few minutes to talk about the geology field trip? Dr Boyd said she'd come by at eleven to see how our report's going.
Marcus: Sure. I've got my notes here. I can't believe it's already two weeks since we got back.
Ellie: I know. What did you think of it, overall?
Marcus: I really enjoyed it. I'd been worried about the walking, because I'm not that fit, but it was fine. The one thing I'd complain about is the time. We only had three days, and we spent most of the first one on the coach.
Ellie: Yes, I'd have liked longer too. The hostel wasn't bad though, was it?
Marcus: Better than I expected, and the food was great.
Ellie: OK, so, the report. We've got to choose one of the three places we visited. I was thinking about the quarry.
Marcus: Mm, the quarry was interesting, but every group's going to choose that, because it was the easiest place to collect samples. What about the cliffs at Easton Bay?
Ellie: We hardly collected anything there. It was pouring with rain.
Marcus: True, but I took about sixty photographs, and you did those detailed drawings of the layers in the rock. Dr Boyd told me that your drawings were the best in the class.
Ellie: Did she? Well, all right then. The cliffs. It'd be good to do something different.
Marcus: Great. Oh, here she is.
Dr Boyd: Good morning. Have you decided on your location?
Ellie: Yes, the cliffs at Easton Bay.
Dr Boyd: Excellent. That's a brave choice. What will be the main focus?
Ellie: We'd like to explain how the different layers were formed. There's that thick band of pale limestone, and then the dark layer above it.
Dr Boyd: And what do you think the dark layer tells us?
Marcus: At first I thought it was from a volcano. But then I looked at it under the microscope, and it's full of tiny pieces of plants. So we think it must have been a swamp.
Dr Boyd: Precisely. The sea went down, and the area became a swamp. Many students make the same mistake about the volcano, so do explain in the report how you ruled it out.
Ellie: We also found some shells in the limestone. I've identified most of them, but there's one I'm not sure about.
Dr Boyd: Let me see the photo. Hmm. I wouldn't like to say. I'd suggest you show it to Dr Lang in the museum. He's the expert on shells.
Ellie: OK, I'll send him an email.
Dr Boyd: What about the structure of the report? How far have you got?
Marcus: I've written a draft of the introduction, about eight hundred words.
Dr Boyd: Eight hundred? The whole report is only two and a half thousand. What have you put in it?
Marcus: Well, the history of the area, and the weather, and how we got there.
Dr Boyd: I'm afraid that most of that isn't necessary. The reader wants to know what question you're asking, and why it matters. I'd cut it to about two hundred words.
Marcus: Oh. OK. That's a bit painful, but I see what you mean.
Dr Boyd: And make sure you include a good map. I was disappointed last year, because so many students simply copied one from the internet. I'd like you to draw your own, and please don't forget the scale. You'd be amazed how many people leave it off.
Ellie: We've got all the measurements, so that shouldn't be a problem.
Dr Boyd: Good. Now, have you thought about the last section? The conclusion?
Ellie: Not really. We thought we'd just summarise what we'd found.
Dr Boyd: You could do more than that. You might talk about the future of the cliffs. As you saw, the sea's wearing them away very quickly, about a metre every year. There's a farm at the top which will probably be lost before long. That would make your report relevant to people who aren't geologists.
Marcus: That's a good idea. The farmer actually spoke to us. He said his grandfather's barn had already fallen into the sea.
Dr Boyd: Then use it. A short quotation from him would bring the whole thing to life, but you'd need to ask for his permission first.
Marcus: I've got his phone number, so I'll give him a ring tonight.
Dr Boyd: Right. And how are you going to divide up the rest of the work?
Ellie: I'm going to do the map, since I like drawing. And Marcus is better with computers, so he'll make the graphs.
Marcus: And we'll write the main part together. After that we'll swap, and check each other's sections for mistakes.
Dr Boyd: That sounds very sensible. Remember that the deadline's been changed. It's the twentieth now, not the seventeenth, because the library's closed for two days. Any more questions?
Ellie: Just one. How should we list the websites we used?
Dr Boyd: There's a guide on the department's web page. Follow that exactly, because you'll lose marks if you don't. Good luck!"""

S4 = """Good morning. Last week we looked at buildings and their use of energy. Today I want to consider what architects and engineers can learn from nature. This approach is called biomimicry, from two Greek words meaning life and to imitate. The idea is simple. Living things have been solving problems for almost four billion years, and those solutions that didn't work have disappeared. So when we have a problem of design, it makes sense to ask whether nature has already found an answer.

Let me begin with a small and very well-known example. In nineteen forty-one, a Swiss engineer named George de Mestral went for a walk in the mountains with his dog. When he got home, he noticed that the dog's coat was covered with the seeds of a plant. Most of us would have pulled them off and thought no more about it, but he put one under a microscope. He saw that it was covered with hundreds of tiny hooks, which had caught on the loops of the animal's hair. It took him more than ten years to copy this in fabric, but the result was the fastener that's now found on shoes, bags and jackets, and which has even been used by astronauts, to stop objects from floating away.

My second example comes from Japan. The high-speed trains there are famous, but in the nineteen nineties engineers had a problem with one of the new models. Every time the train came out of a tunnel, it pushed the air in front of it, and this caused a noise like thunder, which disturbed people living four hundred metres away. One of the engineers, Eiji Nakatsu, was a keen birdwatcher. He knew that the kingfisher can dive from the air into the water with hardly a splash, because of the shape of its beak, which is long and pointed. So the front of the train was redesigned in the same way. The new train was not only quieter. It also used fifteen per cent less electricity, and travelled ten per cent faster.

Now let's move on to buildings. In Harare, the capital of Zimbabwe, there's a large office and shopping complex known as the Eastgate Centre, which was completed in nineteen ninety-six. The architect, Mick Pearce, was asked to design it without conventional air conditioning, because that would've been too expensive to install and maintain. He found his inspiration in the tall mounds that are built by termites. These insects grow a kind of fungus for food, which must be kept at an almost constant temperature, although outside it may be close to freezing at night and over forty degrees in the day. At the time, it was believed that the termites managed this by opening and closing small holes, so that cool air entered at the bottom, and warm air left through the top, as it does in a chimney.

The Eastgate Centre works on that principle. At night, fans draw in cool air from outside, and this cools the thick concrete floors. During the day, the floors take in heat from the people and the machines, and the warm air rises and leaves through chimneys on the roof. The building uses far less energy than others of the same size, and because of the money that was saved, the rents are lower too.

There's an interesting twist to this story. More recent research has shown that termite mounds don't actually work in quite the way that Pearce believed. They behave less like a chimney and more like a lung, with air moving in and out as the temperature changes between day and night. So the building was based on a theory that was partly mistaken, and yet it's a great success. I think there's a lesson in that. Nature is a source of ideas. It isn't a set of instructions.

That brings me to the limits of biomimicry. The first is scale. Something that works for an insect may not work for a building, because when an object becomes larger, its weight increases much faster than its strength. The second limit concerns materials. A spider makes its silk at the temperature of its own body, using nothing but water and protein, whereas our factories need great heat and strong chemicals. We can copy the shape of a natural thing quite easily, but copying the way it's made is far more difficult. And third, we shouldn't assume that a product is good for the environment merely because it was inspired by nature. The fastener I described earlier is made of nylon, which comes from oil.

Even so, the field is growing rapidly. At the moment, researchers are studying the skin of sharks, which is covered with tiny ridges that make it hard for bacteria to settle, and they hope to use a similar surface in hospitals. Others are looking at a beetle that lives in the Namib Desert, and which collects drinking water from the fog on its back.

For next week, I'd like you to choose one plant or animal, and to write a page on what an engineer might learn from it. Thank you."""

USES = [("A", "a place for families in bad weather"), ("B", "evening courses"), ("C", "the study of wildlife"), ("D", "a restaurant"),
        ("E", "work by local artists"), ("F", "film shows"), ("G", "the preservation of a historic object")]

PARTS = [
    {"title": "Section 1: Hiring a car", "title_mn": "1-р хэсэг: Машин түрээслэх", "minutes": 8, "transcript": S1,
     "voices": {"Assistant": "en-GB-Chirp3-HD-Orus", "Customer": "en-GB-Chirp3-HD-Zephyr"},
     "instructions": "Questions 1-10: Complete the booking form. Write ONE WORD AND/OR A NUMBER for each answer.",
     "instructions_mn": "1-10: Захиалгын маягтыг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ба/эсвэл ТОО бичнэ.",
     "questions": [
         gap(0, "Customer: Amelia ______", ["thornbury"], "She spells it: T-H-O-R-N-B-U-R-Y."),
         gap(0, "First day of hire: ______ July", ["7", "7th", "seventh", "the seventh"], "They arrive on the third, but do not need the car until the seventh."),
         gap(0, "Collect the car from: the ______ office", ["harbour", "harbor"], "It is nearer the hotel, and there is a queue at the airport."),
         gap(0, "Price per day: £______", ["42", "forty-two", "forty two"], "The manual car. The automatic costs £51."),
         gap(0, "Free extras: a child seat and a ______ box", ["cool"], "They do not have roof boxes."),
         gap(0, "Second driver: £______ a day", ["5", "five"], "An extra five pounds a day."),
         gap(0, "Both drivers must bring: their original driving ______", ["licence", "license"], "A photograph on a phone is not accepted."),
         gap(0, "Nearest petrol station: on ______ Lane", ["mill"], "Opposite the cinema."),
         gap(0, "Insurance does not cover: damage to the ______", ["tyres", "tires"], "Many of the roads are rough."),
         gap(0, "Recommended visit: a museum about ______", ["fishing"], "In the village near the north beach."),
     ]},
    {"title": "Section 2: The Old Harbour project", "title_mn": "2-р хэсэг: Хуучин боомтын төсөл", "minutes": 8, "transcript": S2,
     "voices": {"Manager": "en-AU-Chirp3-HD-Charon"},
     "instructions": "Questions 11-14: Choose the correct letter, A, B or C.  Questions 15-20: What will each building be used for? Choose the correct letter, A-G (one letter is not needed).",
     "instructions_mn": "11-14: Зөв үсгийг (A, B эсвэл C) сонгоно уу.  15-20: Барилга бүрийг юунд ашиглах вэ? Зөв үсгийг (A-G) сонгоно уу. Нэг үсэг илүү.",
     "questions": [
         mcq(0, "What did local people want the harbour to become?", [("A", "a shopping centre"), ("B", "a housing area"), ("C", "a free public space")], "C", "A place that everybody could enjoy without having to spend money."),
         mcq(0, "Who provided most of the money?", [("A", "the National Lottery"), ("B", "local businesses"), ("C", "the council")], "A", "Just over half. The council gave about a third."),
         mcq(0, "Why was the opening delayed?", [("A", "The walls had to be repaired."), ("B", "The remains of a ship were found."), ("C", "There was not enough money.")], "B", "Work stopped while archaeologists studied it. The walls were solid."),
         mcq(0, "What does the speaker say about getting to the harbour?", [("A", "The car park is not for most visitors."), ("B", "There is no way to reach it by bicycle."), ("C", "The bus will always be free.")], "A", "The car park is for disabled visitors only. The bus is free for the first month."),
         ending(0, "Customs house", USES, "B", "The college will run evening classes."),
         ending(0, "Ice store", USES, "F", "It has no windows, so it is ideal for films."),
         ending(0, "Rope works", USES, "G", "The old ship will be preserved behind a glass wall."),
         ending(0, "Sail loft", USES, "E", "Eight studios for artists."),
         ending(0, "Fish market", USES, "A", "A covered play area for rainy days."),
         ending(0, "Lighthouse", USES, "C", "A group will count sea birds from the top floor."),
     ]},
    {"title": "Section 3: Geology field trip report", "title_mn": "3-р хэсэг: Геологийн хээрийн дадлагын тайлан", "minutes": 7, "transcript": S3,
     "voices": {"Ellie": "en-GB-Chirp3-HD-Aoede", "Marcus": "en-GB-Chirp3-HD-Fenrir", "Dr Boyd": "en-AU-Chirp3-HD-Kore"},
     "instructions": "Questions 21-26: Choose the correct letter, A, B or C.  Questions 27-30: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "21-26: Зөв үсгийг (A, B эсвэл C) сонгоно уу.  27-30: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         mcq(0, "What did both students dislike about the field trip?", [("A", "It was too short."), ("B", "The walking was difficult."), ("C", "The food was poor.")], "A", "Only three days, and one of them mostly on the coach. Ellie would have liked longer too."),
         mcq(0, "Why does Marcus not want to write about the quarry?", [("A", "They have no samples from it."), ("B", "Other groups will choose it."), ("C", "It was raining when they went there.")], "B", "Every group is going to choose it."),
         mcq(0, "What does the dark layer in the cliffs show?", [("A", "There was once a volcano nearby."), ("B", "The sea level rose."), ("C", "The area used to be a swamp.")], "C", "It is full of tiny pieces of plants."),
         mcq(0, "What does Dr Boyd advise Ellie to do about the unknown shell?", [("A", "look for it in a book"), ("B", "ask a colleague at the museum"), ("C", "leave it out of the report")], "B", "Dr Lang is the expert on shells."),
         mcq(0, "What is wrong with Marcus's introduction?", [("A", "It contains unnecessary information."), ("B", "It is not detailed enough."), ("C", "It does not mention the weather.")], "A", "Most of the history, weather and travel is not needed."),
         mcq(0, "What disappointed Dr Boyd about last year's reports?", [("A", "The measurements were wrong."), ("B", "They were handed in late."), ("C", "The maps were copied.")], "C", "Many students copied one from the internet."),
         gap(0, "The map must show the ______.", ["scale"], "Many people leave it off."),
         gap(0, "The conclusion could discuss a ______ that may soon be lost to the sea.", ["farm"], "It is at the top of the cliffs."),
         gap(0, "Marcus will use his computer skills to make the ______.", ["graphs"], "Ellie will draw the map."),
         gap(0, "The deadline has changed because the ______ will be closed.", ["library"], "It is now the twentieth, not the seventeenth."),
     ]},
    {"title": "Section 4: Lecture on design inspired by nature", "title_mn": "4-р хэсэг: Байгалиас санаа авсан дизайны тухай лекц", "minutes": 7, "transcript": S4,
     "voices": {"Lecturer": "en-GB-Chirp3-HD-Charon"},
     "instructions": "Questions 31-40: Complete the notes. Write ONE WORD ONLY for each answer.",
     "instructions_mn": "31-40: Тэмдэглэлийг бөглөнө үү. Хариулт бүрт НЭГ ҮГ ЛЭЭ бичнэ.",
     "questions": [
         gap(0, "George de Mestral studied the ______ of a plant that stuck to his dog.", ["seeds", "seed"], "He looked at one under a microscope."),
         gap(0, "He found that they were covered with small ______.", ["hooks", "hook"], "They caught on the loops of the dog's hair."),
         gap(0, "A Japanese train made a loud noise when it left a ______.", ["tunnel"], "It pushed the air in front of it."),
         gap(0, "The front of the train was given the shape of a bird's ______.", ["beak"], "The kingfisher enters water with hardly a splash."),
         gap(0, "The new train was quieter and faster, and it used less ______.", ["electricity"], "Fifteen per cent less."),
         gap(0, "Termites keep a steady temperature because they grow a ______ for food.", ["fungus"], "It must be kept at an almost constant temperature."),
         gap(0, "In the Eastgate Centre, cool night air lowers the temperature of the concrete ______.", ["floors", "floor"], "They then take in heat during the day."),
         gap(0, "Newer research suggests that a termite mound works like a ______.", ["lung"], "Not like a chimney, as the architect believed."),
         gap(0, "When an object gets larger, its ______ grows faster than its strength.", ["weight"], "This is the problem of scale."),
         gap(0, "A surface based on the skin of ______ may be used in hospitals.", ["sharks", "shark"], "Bacteria find it hard to settle on its tiny ridges."),
     ]},
]
