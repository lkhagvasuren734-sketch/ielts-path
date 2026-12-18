"""Picture plan for Practical English: every topic is cut into scenes, each scene covers a run of sentences (it starts at
sentence index `start`) and has a picture `<scene>-<n>.webp` (n = 1, 2, ...). The English text is the prompt for an image
generator (see /mnt/project-files/ielts-path/design/scene-prompts-v2.md). The picture always shows what the sentences say."""

def _p(raw: str) -> list[tuple[int, str]]:
    out = []
    for line in raw.strip().splitlines():
        a, b = line.split("|", 1)
        out.append((int(a), b.strip()))
    return out

SCENE_PLAN: dict[str, list[tuple[int, str]]] = {
"shop": _p("""
0|Inside a big shopping mall atrium, a young woman with a brown bun asks a mall assistant for directions to the shoe shop, a glass escalator behind them
2|In a clothes shop, the woman asks a shop assistant for a larger size, the assistant turns towards the stockroom door
4|The woman holds a jacket and looks at its price tag, the assistant points at a bright 20% OFF sign above the rail
8|A fitting-room corridor: the woman holds clothes and the assistant points to the curtained fitting rooms, the woman then holds a jacket that is too big
12|At the till the woman puts the chosen jacket on the counter, the assistant holds out a paper bag, the woman shows her own cloth bag
15|At the checkout the woman pays with a credit card on the card machine, the assistant hands over a receipt and coins
18|At the customer service desk the woman holds a jacket and a receipt, the assistant nods about returning it
20|Inside the mall the woman looks up at a hanging CHECKOUT sign, a shop front and the cash desks at the front of the shop in the background
"""),
"work": _p("""
0|Office entrance in the morning: a friendly colleague welcomes a new young woman named Sara at the glass door
2|The colleague shows Sara her desk with a computer and a small plant in an open-plan office
3|A corridor on the second floor with a sign MEETING ROOM, Sara asks and the colleague points down the corridor
5|Sara and the colleague look at a wall clock showing half past ten, a meeting is about to start
7|The manager asks for a report, Sara nods, a calendar on the desk shows Friday circled
9|Sara arrives a little late, out of breath, with her bag; the colleague smiles at the door of the meeting room
11|Sara asks the colleague for a moment, they sit at a desk and look at a program on a laptop together
15|At the end of a meeting a colleague writes details, another asks to repeat, a whiteboard shows DEADLINE end of month
19|Evening: Sara says goodbye, packing her bag, a colleague waves, a holiday calendar page next to the desk
"""),
"hotel": _p("""
0|Hotel entrance in the evening: a guest couple with suitcases walk into a warm lobby, a doorman greets them
2|At the reception desk the guest hands her passport to the receptionist, a key-card machine on the desk
4|The receptionist shows a room with a view on a screen, the guest points to a quiet room
6|A hotel corridor on the fifth floor, door number 512, the receptionist gives the key card
7|The hotel restaurant breakfast buffet from seven to ten, a sign shows BREAKFAST 7-10 INCLUDED
11|A guest in a room holds a phone, a Wi-Fi password card is on the desk
13|At the reception a clock shows noon and a CHECK-OUT sign, the guest asks the time
15|A guest points at a broken air conditioner on the wall, a staff member with a toolbox walks in, extra towels on the bed
18|The guest asks the receptionist to call a taxi for seven o'clock, a yellow taxi outside, luggage stored at the front desk
"""),
"visa": _p("""
0|Outside a grand embassy building with a flag, an applicant waits in the queue holding a folder of documents
1|At an embassy window the applicant hands her passport and documents to the officer behind glass
2|The officer asks questions, a small school brochure and a map of London on the applicant's folder
6|The officer asks how long she will stay, a calendar showing six months and a house with a host family drawn on a note
10|The applicant shows her parents' photo and a savings passbook, the officer looks at a return ticket for June 15
14|The officer asks what she does, a student card and a university building poster, a Mongolian flag small on the folder
18|The officer looks at a bank statement showing three months, a stamp ready on the desk
20|The officer smiles and says the visa will be ready in five working days, a calendar with five days marked, the applicant thanks her
"""),
"airport": _p("""
0|Airport check-in hall, a passenger with a suitcase at the counter, a departure board shows SEOUL
2|The passenger gives the agent her passport and ticket, the agent asks about luggage
4|She puts her suitcase on the weighing scale, the small hand bag on her shoulder
6|The agent offers a window or aisle seat on a screen, the passenger points to a window seat
8|The agent hands over a boarding pass showing gate B12, a clock reads ten forty-five and a board says DELAYED 30 MIN
13|The security check: a sign with arrows, a passenger puts her laptop and liquids in a tray, a belt in another tray
18|A long terminal corridor with a gate B12 sign on the left, past a duty-free shop
20|The customs hall with a green DECLARE NOTHING lane, the passenger smiles at the officer
"""),
"taxi": _p("""
0|A city street at dusk: a woman with a suitcase leans to the window of a yellow taxi, the driver smiles
2|Inside the taxi the passenger asks the driver a question, a station clock and a taxi meter on the dashboard
6|The driver puts the suitcase in the boot, the passenger fastens her seat belt
8|Inside the taxi a hand turning the air conditioning vent, the passenger looks relaxed
10|On a busy road the driver looks in the mirror, the passenger asks him to drive slower, a speedometer
12|The driver explains the road with less traffic, a map on the phone holder
14|The taxi stops at a corner, the meter shows 14,000, the passenger takes out a card
16|The driver shows a CASH ONLY sign, the passenger hands over notes and says keep the change
19|The passenger takes a receipt, the driver waves, the taxi's lights fade away in the evening
"""),
"transport": _p("""
0|A bus stop in the city, a woman asks a local about the bus to the city centre, bus number 12 arrives
2|A timetable board at the stop showing every 10 minutes, a ticket machine nearby
6|A ticket machine on the pavement and a driver's window, the woman buys a ticket for 1,000
8|A train platform, the woman asks a guard about the airport, an arrows sign for change at the next station
10|Platform 3 with a train to Bristol and a departure clock 9:15
12|Inside the train, the woman asks if the seat is taken, a man moves his bag
14|Passengers watch the stops on a route display in the train, the museum stop is fourth
18|A metro map on the wall beside the ticket office, the woman looks at it
20|The last-train sign 23:30 on the platform, the woman checks her watch
"""),
"plane": _p("""
0|Inside a plane aisle, a passenger shows her boarding pass to a flight attendant, seat 14A
2|The flight attendant helps lift a bag into the overhead locker, seat belt sign lit
4|The passenger looks at a screen on the seat back showing arrival time 14:40
6|The flight attendant with a drinks trolley offers water, the passenger takes a glass
8|The attendant presents two meals, chicken with rice and pasta, the passenger points to pasta
10|The vegetarian passenger asks, the attendant shows a vegetarian meal tray
12|The passenger covers herself with a blanket brought by the attendant, the cabin is dim
14|The attendant points to a phone, the passenger sets it to flight mode
16|The passenger asks about the toilet, the attendant points to the back of the plane on the left
18|The passenger looks unwell, the attendant brings water and a seat belt sign is on
20|The plane is about to land, the attendant makes an announcement, the seat is upright, a window shows the runway
"""),
"restaurant": _p("""
0|Restaurant entrance in the evening, a couple asks the host for a table for two
2|The host checks a reservation book under DAVIS 7:00, then leads them to a table with menus
4|The couple sits at a table by the window and asks for more time, the waiter holds a notepad
7|The couple asks the waiter for his recommendation, a menu shows GRILLED SALMON
10|The customer asks about soup, the waiter shakes his head, a vegetable soup bowl; another card says NUTS ALLERGY
14|The waiter pours water for one person, the other says just water, a drinks menu
16|The food arrives, the waiter says enjoy, steaming dishes on the table
17|The customer points at the wrong dish, the waiter apologises and takes it back
19|The couple asks for the bill, a small bill folder, SERVICE INCLUDED on it, the waiter smiles
"""),
"school": _p("""
0|A school gate on the first day, a new student Amy meets her teacher Mr Lee
3|A school corridor with room numbers, Amy asks where room 204 is, the teacher points up the stairs
5|A classroom clock shows 8:30, a timetable board, Amy looks at it
7|The school library next to the gym, a sign LIBRARY, Amy looks in
9|The teacher hands Amy a school uniform in a bag
11|The school canteen at lunchtime, a clock shows 12:15, trays and tables
13|Amy reads her timetable: maths first, then English, a classmate Tom sits beside her
17|In class, the teacher says open your books to page ten, Amy asks to repeat
19|A classroom, Amy raises her hand to ask a question, the teacher smiles, Amy thanks her
"""),
"kids": _p("""
0|A child's bedroom in the morning, a mother gently wakes her sleepy child, sunlight through the window
3|A bathroom, the child brushes teeth and washes the face, a mother helps with a towel
4|The child shows a blue jumper, the mother holds a warm coat by the door, it's cold outside
6|The kitchen table: porridge and milk for breakfast, the mother serves it
9|By the door, the child searches for the pencil case, the mother points to the table, school bag packed
12|At a pedestrian crossing the mother holds the child's hand, both carry school bags
13|At home, mother and child doing homework together at a table, an evening lamp
15|A living room: toys on the floor, the child puts them away, then watches cartoons for half an hour on a TV, a bath ready
18|The mother hugs the child, a gold star, a gentle sorry moment, the child apologising
21|Bedtime: the mother reads a story book, the night light and a teddy bear, a moon in the window
"""),
"doctor": _p("""
0|A clinic reception, a patient with an appointment at ten o'clock, the nurse points to the waiting chairs
2|In the doctor's room the patient with a sore throat describes symptoms, the doctor listens
6|The doctor takes the patient's temperature, a thermometer, then looks into the open mouth
8|The patient says she is allergic to penicillin, a note on the doctor's computer, no other medicine
12|The doctor listens to the patient's chest with a stethoscope, the patient breathes in deeply
13|The doctor explains it is a throat infection, a throat diagram on the wall
15|The doctor writes a prescription, a box of antibiotics, a note take one tablet three times a day
17|The doctor advises rest for three days, a glass of water and a bed drawing on a note
19|The patient smiles at the door, a calendar shows one week check-up, thank you
"""),
"pharmacy": _p("""
0|A green-cross pharmacy shop front, a woman with a cold enters, coughing
3|At the counter the pharmacist recommends tablets for cold, the woman coughs and sneezes
6|The pharmacist shows the box and says they can make you sleepy, a no-car sign
8|The woman gives her doctor's prescription to the pharmacist, who prepares it in the back
10|The pharmacist asks about allergies, the woman says aspirin, a warning sign no aspirin
13|Painkillers on the counter and a glass of water, the pharmacist explains
15|Plasters and bandages on a shelf behind the woman, the pharmacist points
17|The woman pays at the till, a receipt shows 15,000 tugrik
19|The pharmacist advises to take it with food and see a doctor in three days, a calendar
"""),
"bank": _p("""
0|A bank hall: a customer asks a clerk to open an account, a passport and a document on the desk
3|The clerk offers a current or savings account on a brochure, the customer fills in a form and signs
6|A sign NO MONTHLY FEES FOR STUDENTS, the clerk explains, a card arrives by post in five days
10|The customer fills a deposit slip and hands cash to the teller
12|The customer withdraws cash at the counter, a balance receipt, the teller shows the account balance
16|The customer asks about a transfer abroad, the clerk shows a fee table 10,000
18|The customer has lost her bank card and looks worried, the clerk blocks it on the computer
20|The clerk helps the customer log in to the online banking app on her phone, smiling
"""),
"directions": _p("""
0|A busy street corner, a lost tourist with a backpack asks a local, a street sign
2|The local points straight ahead and left, a sign to the central station, ten minutes on foot
6|The tourist shows a map, the local points to the spot where they are
8|A set of traffic lights and a bridge, a big bank building in the distance
10|A pharmacy opposite the post office, the local points to it, bus stop nearby
14|A bus stop where bus 23 to the airport waits, the tourist asks the local
16|The tourist repeats the directions, the local gestures step by step with turn left, go straight
18|A fork in the road, the tourist went the wrong way and the local points back to the corner
20|A museum next to a park, the tourist thanks the local, a bright sunny day
"""),
"phone": _p("""
0|A dental clinic reception, the receptionist on the phone, a sign BRIGHT DENTAL CLINIC
1|A woman on the phone at home, an appointment calendar showing Thursday 3 pm
6|The caller gives her name and number, the receptionist writes it down in a book
8|A man's office door, the secretary says he is in a meeting, a message pad and a phone
12|The caller on a bad phone line, wiggly sound waves, asks to speak more slowly
14|A woman on the phone with a wrong number, an embarrassed face, the other apologises
16|A woman calling about a job advertisement, a newspaper with a job ad, the receptionist transfers the call
18|A calendar page with Friday 2 pm free, the caller changes her appointment
20|The caller says goodbye and hangs up smiling, the receptionist says thank you
"""),
"interview": _p("""
0|An office door, a candidate in a suit enters and the interviewer invites her to sit down
2|The candidate talks about herself, a CV on the table, the interviewer listens
4|A company building poster GROWING, the candidate explains why she wants the job
6|The candidate lists strengths with hand gestures, a notepad with HARD-WORKING TEAM PLAYER
10|A difficult situation story: a whiteboard with a tight deadline and a task plan
12|A candidate relaxing with a short break and a list, a cup of tea
14|A career ladder poster, the candidate imagines a senior role in five years
16|A calendar showing two weeks' time, the candidate says when she can start
18|A page showing working hours 9-6 and salary, the interviewer explains and answers questions
21|At the door, the candidate shakes hands and thanks the interviewer
"""),
"supermarket": _p("""
0|A large supermarket entrance with trolleys and baskets, a shopper asks an assistant for rice in aisle three
2|The bakery section at the back with fresh bread, the shopper holds a loaf
4|The vegetable section: apples at 4,000 a kilo, the shopper asks for half a kilo of tomatoes and the assistant weighs them
8|The frozen food freezers by the wall, the shopper asks, the assistant points
10|The shopper checks the milk's expiry date on a carton in the chilled aisle
12|A basket stack at the entrance and a trolley, the shopper picks a basket
14|A special offer sign BUY ONE GET SECOND HALF PRICE, the shopper holds the item
16|At the customer desk, the shopper fills a loyalty card form, a pen and card
19|The checkout till, the shopper puts her card in the machine
21|A cashier packs eggs carefully in a bag, a receipt, a smile
"""),
"smalltalk": _p("""
0|A park with a cafe terrace, two young people meet and shake hands, a mongolian flag badge on a backpack
2|They sit with coffee and talk about where they are from, a small map and a city skyline
4|One says she has been here two months, a calendar, she looks thoughtful
6|They talk about their jobs: a university building and an office building in the background
10|They walk in the city, shop windows glowing, one says she loves it
12|A table with books, a cooking pot and walking shoes on a table beside them, hobbies
14|The weather is lovely: sunshine, warm day, light jackets, an outdoor table
16|One invites the other for coffee, a coffee cup with a heart, both smile
18|They exchange phone numbers, a phone screen, a friendly wave goodbye
"""),
"apartment": _p("""
0|A woman on the phone at home looks at a flat to rent listing on a laptop
2|The woman and an agent outside a block of flats, the agent holds a key, the address on a note
4|Inside the flat: a living room, two bedrooms, a kitchen and a bathroom door visible
6|The agent shows a rent figure 800,000 and a bills note, electricity and internet extra
10|A furnished flat: a bed, a sofa and a washing machine, the agent points
12|A lift in the hall, a fourth floor button, a bus stop outside the window two minutes away
16|A deposit and contract on the table, a calendar for twelve months
20|A small cat in the flat, a pet note, the agent says ask first
22|The tenant gets keys, boxes and a calendar page 1st of next month, she smiles
"""),
"post": _p("""
0|A post office with a red roof, a woman holds a parcel, the post clerk behind the counter
1|The clerk weighs the parcel on a scale, a fragile glasses sticker on the box
4|A price board airmail 40,000 and express, a world map with London
8|The clerk shows an express delivery leaflet, three days, a tracking receipt
12|The woman buys stamps for Japan, stamps on the counter, a small envelope
14|A red postbox outside next to the door, the woman posts a letter
16|The woman waits for a parcel, shows an ID and a collection slip to the clerk
18|The woman writes the address in capital letters on a form, a pen and a form
20|A money transfer form at the counter, the clerk hands over a form, the woman says thank you
"""),
"gym": _p("""
0|A gym reception with a membership poster, a woman asks to join, the receptionist smiles
2|A price board 100,000 per month and opening hours 6 am to 10 pm
6|The receptionist gives a tour: weights area and cardio machines upstairs
8|A group class timetable: yoga, spinning, aerobics, the woman reads it
10|A beginner at a machine, a trainer shows how to adjust the seat
12|The trainer helps keep the back straight, a number of three sets and twelve reps on a board
15|The woman is out of breath, sits down with a water bottle
17|A corridor with changing rooms and lockers on the left
19|A towel rack and a small fee sign, the woman asks about a towel
21|The trainer and the woman look at a training plan on a clipboard, a calendar Monday
"""),
"emergency": _p("""
0|A street accident scene at dusk, a woman on her phone calling an ambulance, a bus stop and bank in the background
3|The dispatcher on the other side of the phone, a person lying on the road, the woman stays calm
6|The woman points to a bus stop opposite a bank and gives the location, an ambulance arrives with lights
8|A burning building with smoke, a woman calls the fire brigade, people leaving the building
10|A woman reports a stolen wallet to a police officer at a station, a train in the background
14|A traveller with a lost passport at the police desk, an embassy flag on a poster
16|A friend not breathing, the woman and the dispatcher on the phone, hands doing first aid
18|A woman feels dizzy, sitting on a bench, breathing slowly
20|The paramedics arrive, a woman thanks them, the police officer nods
"""),
"salon": _p("""
0|A hair salon front, a woman asks the hairdresser for an appointment, a barber pole outside
2|Inside the salon the woman sits in a chair, the hairdresser offers coffee
4|The woman asks for a trim, about two centimetres, the hairdresser shows two fingers
8|The hairdresser washes the woman's hair at a basin
10|The hairdresser asks about a short fringe, scissors and a comb in hand
12|A cut at the back, the woman checks the mirror, short hair pieces on a cape
14|Hair dye: brown colour in a bowl, a clock showing an hour, foil
16|Blow-dry and style, the hairdresser holds a mirror, the woman smiles
19|At the counter the woman pays 30,000 and books the next appointment in a diary
"""),
"online": _p("""
0|A woman at home with a laptop, a shop page showing shoes in size 39, a basket button
2|A delivery page on the laptop showing 3-5 working days and free delivery over 50,000
6|The checkout page: cash on delivery option highlighted, a small parcel icon
8|A confirmation email missing on a phone, the spam folder, the woman looks worried
10|A tracking map on a phone, a van out for delivery, a calendar yesterday
12|A courier at the door hands over a damaged parcel, the woman takes a photo
14|The woman packs a jacket back into a box, a size tag too small, a free return label
18|A refund notice on the phone, a calendar 5-7 days, a coin icon
20|An exchange: a bigger jacket in a new box, the woman smiles
"""),
}


# Who the "b" speaker is in each topic's pictures: "f" = woman, "m" = man. Used to pick a matching voice.
STAFF_GENDER = {
    "airport": "f", "apartment": "f", "bank": "f", "directions": "m", "doctor": "m", "visa": "m", "emergency": "m", "gym": "m",
    "hotel": "f", "interview": "m", "kids": "f", "work": "m", "online": "m", "pharmacy": "f", "phone": "f", "plane": "f",
    "post": "m", "restaurant": "m", "salon": "f", "school": "m", "shop": "f", "smalltalk": "m", "transport": "m",
    "supermarket": "f", "taxi": "m",
}
# Pictures whose other person is not the topic's usual gender (checked against the pictures one by one):
# the nurse at the desk, the porter at the hotel door, the woman interviewer in two scenes, the woman visa officer in two.
# Online shopping: the courier is a man.
STAFF_PICTURE_GENDER = {("doctor", 0): "f", ("hotel", 0): "m", ("interview", 2): "f", ("interview", 7): "f",
                        ("visa", 5): "f", ("visa", 7): "f"}


def staff_gender(slug: str, picture: int) -> str:
    return STAFF_PICTURE_GENDER.get((slug, picture)) or STAFF_GENDER.get(slug, "m")
