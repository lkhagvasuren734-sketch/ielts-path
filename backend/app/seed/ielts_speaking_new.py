"""IELTS Speaking sets built like the real interview: Part 1 = three familiar topics with four questions each (about 5 minutes);
Part 2 = one cue card (1 minute of notes, 1-2 minutes of speech); Part 3 = six discussion questions linked to the Part 2 theme (4-5 minutes).
All questions are our own. Cue cards and the first three Part 3 questions of each set come from the earlier version of the set."""
from app.seed.ielts_sets_lib import speaking_parts

# set -> ([(topic, [4 questions]) x3], [3 extra Part 3 questions])
NEW = {
    1: ([("Hometown", ["Where is your hometown, and what do you like about it?", "Has your hometown changed much since you were a child?", "Would you like to live there in the future? Why or why not?", "What would you show a visitor first in your hometown?"]),
         ("Study", ["Do you prefer to study in the morning or in the evening? Why?", "Where do you usually study?", "Do you like studying alone or with other people?", "What is the most useful thing you have learned recently?"]),
         ("Music", ["What kind of music do you enjoy?", "Do you play any musical instrument?", "When do you usually listen to music?", "Has your taste in music changed over the years?"])],
        ["Do you think the people who influence us most are usually family members or someone else?", "How can teachers influence students beyond what they teach?", "Do famous people have a responsibility to be good examples?"]),
    2: ([("Travel", ["Do you like travelling? Why or why not?", "How do you usually travel when you go on holiday?", "What was the most memorable journey you have made?", "Do you prefer to plan a trip carefully or decide as you go?"]),
         ("Weekends", ["What do you usually do at the weekend?", "Do you prefer to spend your weekend alone or with others?", "Is your weekend routine different from when you were younger?", "What would be your ideal weekend?"]),
         ("Friends", ["How do you usually keep in touch with friends?", "How often do you meet your friends?", "What do you like to do together?", "Do you think it is easy to make new friends as an adult?"])],
        ["How does tourism change the character of a place?", "Is it important for people to visit places in their own country before travelling abroad?", "What can governments do to protect popular tourist sites?"]),
    3: ([("Free time", ["What do you like to do in your free time?", "Do you prefer indoor or outdoor activities?", "Is there a hobby you would like to start?", "How much free time do you have during the week?"]),
         ("Food", ["What kind of food do you enjoy cooking or eating?", "Do you often eat at home or in restaurants?", "Is there a traditional dish in your country that you like?", "Have your eating habits changed in recent years?"]),
         ("Daily routine", ["What is your daily routine like?", "Which part of the day do you enjoy most?", "Do you plan your day or do things as they come?", "What would you change about your routine if you could?"])],
        ["Which skills will be the most important for young people in the future?", "Should schools teach practical skills such as cooking and managing money?", "Why do some people give up when they try to learn something new?"]),
    4: ([("Helping", ["Do you often help other people?", "Who helps you most in your daily life?", "Do you think it is good to ask for help when you need it?", "Have you ever received help from a stranger?"]),
         ("Neighbours", ["Do you know your neighbours well?", "What do you like about the people who live near you?", "Do neighbours help each other more in small towns than in cities?", "Have you ever had a problem with a neighbour?"]),
         ("Shopping", ["Do you like shopping? Why or why not?", "Do you prefer shopping online or in shops?", "What was the last thing you bought that you were really pleased with?", "Do you think people buy too many things they do not need?"])],
        ["Why do some people volunteer their time to help others?", "Is it the government's responsibility to help people in need, or should individuals do more?", "How do people in your culture show kindness to guests?"]),
    5: ([("Reading", ["Do you enjoy reading? What kinds of things?", "Do you prefer paper books or reading on a screen?", "Did you read much when you were a child?", "Do you often recommend books to other people?"]),
         ("Films", ["How often do you watch films?", "Do you prefer watching films at home or at the cinema?", "What kind of films do you enjoy most?", "Do you ever watch films in other languages?"]),
         ("Phones", ["How often do you use your phone each day?", "What do you mainly use it for?", "Do you think people use their phones too much?", "Could you live without your phone for a week?"])],
        ["Why do some stories become popular all over the world?", "Do you think books will always be more valuable than films for learning?", "What responsibility do writers and film-makers have towards their audience?"]),
    6: ([("Technology", ["What technology do you use most in your daily life?", "Do you like trying new gadgets?", "Who in your family is best with technology?", "Do you think technology makes life easier or more complicated?"]),
         ("Work or study", ["Do you work or are you a student?", "What do you like most about it?", "What would you like to change about it?", "How do you get to your workplace or school?"]),
         ("Weather", ["What is the weather like in your country?", "What is your favourite season? Why?", "Does the weather affect your mood?", "What do people do in your country when the weather is very hot or cold?"])],
        ["How might artificial intelligence change the way people live in the next twenty years?", "Do you think children should have their own phones or computers?", "Is it possible for people to live without technology today?"]),
    7: ([("Work", ["What do you do at the moment, work or study?", "Why did you choose that job or subject?", "What is the most difficult part of it?", "Would you like to change it in the future?"]),
         ("Transport", ["How do you usually travel around your town?", "What is public transport like where you live?", "Would you ever consider cycling to work or school?", "How could transport in your area be improved?"]),
         ("Home", ["Do you live in a house or a flat?", "What is your favourite room? Why?", "Would you like to move to a different home in the future?", "How have homes in your country changed over the years?"])],
        ["What qualities make someone a good leader at work?", "Is it more important to earn a high salary or to enjoy your job?", "How will robots and computers change the jobs people do?"]),
    8: ([("Time", ["Are you usually on time for things?", "Do you like to be early or just on time?", "How do you feel when other people are late?", "Do you use any tools to manage your time?"]),
         ("Queues", ["Do you mind waiting in queues?", "Where do people usually have to wait for a long time in your country?", "What do you do when you have to wait?", "Do you think people are less patient than before?"]),
         ("Family", ["Do you have a large family?", "Who in your family are you closest to?", "How often do you see your relatives?", "What do you enjoy doing with your family?"])],
        ["Is it ever a good thing to wait for something instead of having it immediately?", "How do shops and services try to make waiting more pleasant?", "Do you think life is too fast in modern cities?"]),
    9: ([("Celebrations", ["How do people usually celebrate birthdays in your country?", "Do you like big parties or small gatherings?", "What was your best celebration?", "Do you prefer giving or receiving gifts?"]),
         ("Clothes", ["What kind of clothes do you usually wear?", "Do you wear traditional clothes on special days?", "Do you care about fashion?", "Has the way people dress in your country changed?"]),
         ("Neighbourhood", ["What do you like most about your neighbourhood?", "Are there good places to relax near your home?", "Do you think your neighbourhood is a good place for young people?", "What would you improve in your area?"])],
        ["Why do some countries have many public holidays while others have few?", "Should children be taught about traditional customs at school?", "How do global events, such as sports tournaments, bring people together?"]),
    10: ([("Neighbourhood", ["What do you like most about your neighbourhood?", "Is it a quiet or a busy area?", "Has anything changed there recently?", "Would you recommend it to a visitor?"]),
          ("Internet", ["Do you spend much time online? What for?", "Which websites or apps do you use most?", "Do you think people trust information on the internet too easily?", "Do you ever learn new things online?"]),
          ("Sport", ["Is there a sport you would like to try?", "Do you play or watch sport more often?", "Did you do sport at school?", "Do you think sport is important for young people?"])],
        ["Can failure ever be a good thing in the long term?", "Are people today more afraid to take risks than in the past?", "How do successful people deal with setbacks?"]),
}


def build(n, old_cue, old_p3):
    groups, extra = NEW[n]
    p1, topics = [], []
    for topic, qs in groups:
        for i, q in enumerate(qs):
            p1.append(q)
            topics.append(topic if i == 0 else None)
    parts = speaking_parts(p1, old_cue, old_p3 + extra)
    parts[0].update({"minutes": 5, "min_words": 30, "prompt_topics": topics, "prompt_min_words": [30] * len(p1),
                     "hint": "Three familiar topics, four questions each. Answer each question in 2-4 sentences (about 20-30 seconds). Give a reason or a short example.",
                     "hint_mn": "Танил гурван сэдэв, сэдэв бүрт дөрвөн асуулт. Асуулт бүрт 2-4 өгүүлбэрээр (20-30 секунд) хариул. Шалтгаан эсвэл богино жишээ өг."})
    parts[1].update({"minutes": 8, "min_words": 60, "prompt_min_words": [150] + [60] * (len(old_p3) + len(extra)),
                     "hint": "Part 2: take one minute to make notes, then speak for one to two minutes (about 150-250 words). Part 3: six discussion questions; answer each in 4-6 sentences with reasons and examples.",
                     "hint_mn": "2-р хэсэг: 1 минут тэмдэглэл хийгээд 1-2 минут (ойролцоогоор 150-250 үг) ярь. 3-р хэсэг: 6 хэлэлцүүлгийн асуулт; асуулт бүрт шалтгаан, жишээтэйгээр 4-6 өгүүлбэрээр хариул."})
    return parts
