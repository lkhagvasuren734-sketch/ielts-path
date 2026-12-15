"""Extra IELTS Academic listening practice lessons (own content): one more per section type.
Each entry: (lesson slug, title, title_mn, instructions, script, questions)."""
from app.seed.builder import gap as G
from app.seed.builder import mcq as M

LESSONS = [
    ("section-1-booking-form", "Section 1: booking a course", "1-р хэсэг: курсэд бүртгүүлэх",
     "Complete the form. Write ONE WORD AND/OR A NUMBER for each answer.",
     "Receptionist: Good morning, Riverside Language Centre. How can I help you?\n"
     "Caller: Hello. I'd like to enrol on the evening photography course, please.\n"
     "Receptionist: Of course. Can I take your name? Caller: It's Martin Grey. That's G-R-E-Y.\n"
     "Receptionist: Thank you, Mr Grey. And your phone number? Caller: 07700 543 218.\n"
     "Receptionist: Lovely. The course runs on Wednesdays from six thirty until eight thirty, and it lasts for eight weeks. "
     "It starts on the fourteenth of October.\n"
     "Caller: How much does it cost? Receptionist: It's one hundred and eighty pounds, but students get ten per cent off.\n"
     "Caller: I'm a student at the university, so I'll take the discount. Do I need to bring my own camera?\n"
     "Receptionist: Yes, a basic digital camera is fine. We provide the tripods. The classes are in Room 12, on the second floor.\n"
     "Caller: Great. Can I pay by card? Receptionist: Yes, you can pay online or at reception.",
     [G("Surname: ___", ["Grey", "grey"]), G("Phone number: 07700 ___ 218", "543"), G("Course day: ___", ["Wednesday", "Wednesdays"]),
      G("Start date: ___ October", ["14th", "14", "fourteenth"]), G("Length of course: ___ weeks", ["8", "eight"]),
      G("Room number: ___", "12")]),
    ("section-2-museum-tour", "Section 2: a museum tour", "2-р хэсэг: музейн аялал",
     "Choose the correct letter, A, B or C.",
     "Guide: Welcome to the City Science Museum. My name is Carla, and I'll be showing you around this morning. The tour takes about an hour. "
     "We'll start on the ground floor, where you'll find the space gallery. It was opened last year and is already our most popular exhibition. "
     "Please don't touch the model rockets, but you may try the flight simulator, which is free for visitors under sixteen. "
     "After that, we'll go up to the first floor to see the dinosaur hall. Unfortunately, one section is closed for repairs, so we'll skip the fossil room. "
     "At eleven o'clock there is a short film in the cinema, and then you will have free time before lunch. "
     "The café is on the top floor and has a wonderful view of the river. If you'd like to buy a souvenir, the shop is next to the main entrance. "
     "Finally, please remember that photographs are allowed everywhere except the dinosaur hall.",
     [M("The space gallery is", ["the oldest exhibition", "the most popular exhibition", "closed for repairs"], "the most popular exhibition"),
      M("The flight simulator is free for", ["all visitors", "visitors under sixteen", "students only"], "visitors under sixteen"),
      M("Which part of the dinosaur hall is closed?", ["the fossil room", "the cinema", "the entrance"], "the fossil room"),
      M("Where is the café?", ["on the top floor", "on the ground floor", "next to the entrance"], "on the top floor"),
      M("Photographs are NOT allowed in", ["the space gallery", "the dinosaur hall", "the shop"], "the dinosaur hall")]),
    ("section-3-seminar-preparation", "Section 3: preparing a presentation", "3-р хэсэг: илтгэл бэлтгэх",
     "Choose the correct letter, A, B or C.",
     "Tutor: Right, Priya and James, tell me about your presentation on renewable energy.\n"
     "Priya: We originally wanted to cover solar and wind power, but we realised that was too much for fifteen minutes.\n"
     "James: So we're going to focus on wind farms at sea. Our main reason is that offshore wind is growing faster than any other source.\n"
     "Tutor: Good. What will your sources be? Priya: Mostly government reports, but James found an excellent interview with an engineer.\n"
     "James: I'm a bit worried about the statistics, though. Some of the figures from different reports don't agree.\n"
     "Tutor: Then check the dates. Older figures are often out of date. And how will you divide the talk?\n"
     "Priya: I'll introduce the topic and explain the technology. James will discuss the costs and the environmental effects.\n"
     "Tutor: Fine. Practise with slides, but don't put too much text on them. And please send me the draft by Thursday.",
     [M("Why did they narrow their topic?", ["Fifteen minutes was too short.", "They disliked solar power.", "They lost their notes."], "Fifteen minutes was too short."),
      M("Why did they choose offshore wind?", ["It is growing fastest.", "It is cheapest.", "It is the oldest."], "It is growing fastest."),
      M("What is James worried about?", ["the statistics", "the slides", "the interview"], "the statistics"),
      M("The tutor advises them to", ["check the dates of the figures", "add more text to slides", "drop the interview"], "check the dates of the figures"),
      G("They must send the draft by ___.", ["Thursday", "thursday"])]),
    ("section-4-lecture-sleep", "Section 4: a lecture on sleep", "4-р хэсэг: нойрны тухай лекц",
     "Complete the notes. Write ONE WORD ONLY for each answer.",
     "Lecturer: In today's lecture I'd like to talk about sleep and memory. For many years scientists believed that sleep was simply a time when the brain switched off. "
     "We now know this is not true. Firstly, during deep sleep the brain sorts the information collected during the day, and this process is called consolidation. "
     "In one experiment, students who slept after learning a list of words remembered about forty per cent more than students who stayed awake. "
     "Secondly, dreams seem to play a role in solving problems. Participants who dreamed about a maze task improved their performance the next day. "
     "A third factor is the length of sleep. Teenagers need around nine hours, although most get far fewer, mainly because of late-night screen use. "
     "Finally, researchers have found that a short nap of twenty minutes can improve concentration, whereas longer naps often leave people feeling tired. "
     "To sum up, sleep is not wasted time; it is an active process that protects our memory.",
     [G("During deep sleep the brain sorts information. This is called ___.", ["consolidation", "Consolidation"]),
      G("Students who slept remembered about ___ per cent more words.", ["forty", "40"]),
      G("Dreams may help to solve ___.", ["problems", "problem"]),
      G("Teenagers need about ___ hours of sleep.", ["nine", "9"]),
      G("A nap of ___ minutes can improve concentration.", ["twenty", "20"]),
      G("Sleep is an active process that protects our ___.", ["memory", "Memory"])]),
]
