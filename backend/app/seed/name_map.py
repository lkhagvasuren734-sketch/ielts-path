"""Mongolian first names replaced by English ones in the general-English content (including Bat, Tuya, Bold and Nara; below B1 the
replacements are very common names). Used once on content that is already in the database; new content is written with the English names."""
NAMES = {"Anu": "Ella", "Dorj": "James", "Gerel": "Zoe", "Temuulen": "Daniel", "Saran": "Lucy", "Bayar": "Peter", "Zaya": "Fiona",
         "Temuujin": "Ryan", "Bolor": "Isabel", "Ganbold": "White", "Ariuna": "Maya", "Tuvshin": "Henry", "Sarnai": "Nina",
         "Oyunaa": "Rachel", "Naran": "Leo", "Munkh": "Paul", "Enkhjin": "Alice", "Ganaa": "Noah", "Delgerma": "Laura",
         "Khulan": "Olivia", "Enkhbat": "Adam", "Narantuya": "Helen", "Gantulga": "Luke", "Batbayar": "Chris", "Dolgor": "Clark",
         "Amar": "Alex", "Nomin": "Mary",
         "Bat": "Ben", "Bold": "John", "Tuya": "Anna", "Nara": "Sarah", "Dulmaa": "Jane", "Saruul": "Lisa", "Ganzorig": "Mike",
         "Batbold": "Brown"}
# Mongolian places replaced by very well-known cities (the country, nationality, Gobi and Naadam stay: they are facts, not settings).
# "the Tuul" (river) must come before "Tuul" (a person) so the river is matched first.
PLACES = {"the Tuul": "the Thames", "Tuul": "Tim", "Ulaanbaatar": "London", "Darkhan": "Paris", "Erdenet": "New York", "Khovd": "Sydney",
          "Bayanzurkh": "Brooklyn", "Khuvsgul": "Brighton", "Terelj": "Scotland", "Kharkhorin": "Rome", "Choibalsan": "Cambridge",
          "Bogd Khan mountain": "the mountains"}
NAMES.update(PLACES)
TABLES = ("ielts_tests", "courses", "modules", "lessons", "lesson_content", "assessments", "exercises", "questions", "vocabulary")

# Mongolian-text spellings of the same names (exact phrases, so words like гэрэл "light" or наран "sun" stay)
PHRASES = [('B-A-T-B-A-Y-A-R', 'C-H-R-I-S'),
          ("Ryan: Hi! I'm Ryan. Are you new here? Paris: Yes, I am. My name is Paris. I'm from London. Ryan: Oh, I'm from Paris city! What a funny thing.",
           "Ryan: Hi! I'm Ryan. Are you new here? Emma: Yes, I am. My name is Emma. I'm from London. Ryan: Oh, I'm from Brighton! What a coincidence."),
          ("Paris: I think so. I'm in class 7B.", "Emma: I think so. I'm in class 7B."), ("Paris: Great. Is the school big?", "Emma: Great. Is the school big?"),
          ('Where is Paris from?', 'Where is Emma from?'),
          ('Улаанбаатар', 'Лондон'), ('Дархан', 'Парис'), ('Хөвсгөл', 'Брайтон'), ('Ховд', 'Сидней'), ('Хархорин', 'Ром'),
          ('Нара', 'Сара'), ('Батын', 'Бенийн'), ('Миний нэр Бат', 'Миний нэр Бен'), ('Туяаг', 'Анныг'),
          ('Ану хэнд хэлсэн', 'Элла хэнд хэлсэн'),
          ('Түүний нэр Номин.', 'Түүний нэр Мэри.'),
          ('Тэмүүлэнгийн утас', 'Даниелийн утас'),
          ('Болорын нэг өдөр', 'Изабелийн нэг өдөр'),
          ('харин Ану дуусгасан', 'харин Элла дуусгасан'),
          ("This time tomorrow she'll be taking her IELTS exam.", "This time tomorrow she'll be taking her driving test."),
          ('Маргааш энэ үед тэр IELTS шалгалт өгч байна.', 'Маргааш энэ үед тэр жолооны шалгалт өгч байна.'),
          ('The passive is common in news, science and IELTS Task 1 process diagrams.', 'The passive is common in news, science and descriptions of how things are made.'),
          ('Мэдээ, шинжлэх ухаан, IELTS Task 1-ийн процессын диаграмд түгээмэл.', 'Мэдээ, шинжлэх ухаан, юу яаж хийгддэгийг тайлбарлахад түгээмэл.')]
