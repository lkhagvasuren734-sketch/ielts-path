"""Mongolian first names replaced by English ones in the general-English content (including Bat, Tuya, Bold and Nara). Used once on content that is already in the database; new content is written with the English names."""
NAMES = {"Anu": "Ella", "Dorj": "James", "Gerel": "Zoe", "Temuulen": "Daniel", "Saran": "Lucy", "Bayar": "Peter", "Zaya": "Fiona",
         "Temuujin": "Ryan", "Bolor": "Isabel", "Ganbold": "White", "Ariuna": "Maya", "Tuvshin": "Henry", "Sarnai": "Nina",
         "Oyunaa": "Rachel", "Naran": "Leo", "Munkh": "Paul", "Enkhjin": "Alice", "Ganaa": "Noah", "Delgerma": "Laura",
         "Khulan": "Olivia", "Enkhbat": "Adam", "Narantuya": "Helen", "Gantulga": "Luke", "Batbayar": "Chris", "Dolgor": "Clark",
         "Amar": "Alex", "Nomin": "Mary", "Bat": "Jake", "Bold": "Owen", "Tuya": "Ruby", "Nara": "Megan",
         "Dulmaa": "Grace", "Saruul": "Holly", "Ganzorig": "Frank", "Batbold": "Morgan"}
TABLES = ("ielts_tests", "courses", "modules", "lessons", "lesson_content", "assessments", "exercises", "questions", "vocabulary")

# Mongolian-text spellings of the same names (exact phrases, so words like гэрэл "light" or наран "sun" stay)
PHRASES = [('Нара', 'Меган'), ('Батын', 'Жэйкийн'), ('Бат,', 'Жэйк,'), ('Миний нэр Бат', 'Миний нэр Жэйк'), ('Туяаг', 'Рубиг'),
          ('Ану хэнд хэлсэн', 'Элла хэнд хэлсэн'),
          ('Түүний нэр Номин.', 'Түүний нэр Мэри.'),
          ('Тэмүүлэнгийн утас', 'Даниелийн утас'),
          ('Болорын нэг өдөр', 'Изабелийн нэг өдөр'),
          ('харин Ану дуусгасан', 'харин Элла дуусгасан'),
          ("This time tomorrow she'll be taking her IELTS exam.", "This time tomorrow she'll be taking her driving test."),
          ('Маргааш энэ үед тэр IELTS шалгалт өгч байна.', 'Маргааш энэ үед тэр жолооны шалгалт өгч байна.'),
          ('The passive is common in news, science and IELTS Task 1 process diagrams.', 'The passive is common in news, science and descriptions of how things are made.'),
          ('Мэдээ, шинжлэх ухаан, IELTS Task 1-ийн процессын диаграмд түгээмэл.', 'Мэдээ, шинжлэх ухаан, юу яаж хийгддэгийг тайлбарлахад түгээмэл.')]
