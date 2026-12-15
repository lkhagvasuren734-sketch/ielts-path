"""Mongolian first names replaced by English ones in the general-English content (a few, such as Bat, Tuya, Bold and
Nara, stay). Used once on content that is already in the database; new content is written with the English names."""
NAMES = {"Anu": "Ella", "Dorj": "James", "Gerel": "Zoe", "Temuulen": "Daniel", "Saran": "Lucy", "Bayar": "Peter", "Zaya": "Fiona",
         "Temuujin": "Ryan", "Bolor": "Isabel", "Ganbold": "White", "Ariuna": "Maya", "Tuvshin": "Henry", "Sarnai": "Nina",
         "Oyunaa": "Rachel", "Naran": "Leo", "Munkh": "Paul", "Enkhjin": "Alice", "Ganaa": "Noah", "Delgerma": "Laura",
         "Khulan": "Olivia", "Enkhbat": "Adam", "Narantuya": "Helen", "Gantulga": "Luke", "Batbayar": "Chris", "Dolgor": "Clark",
         "Amar": "Alex", "Nomin": "Mary"}
TABLES = ("courses", "modules", "lessons", "lesson_content", "assessments", "exercises", "questions", "vocabulary")

# Mongolian-text spellings of the same names (exact phrases, so words like гэрэл "light" or наран "sun" stay)
PHRASES = [('Ану хэнд хэлсэн', 'Элла хэнд хэлсэн'),
          ('Түүний нэр Номин.', 'Түүний нэр Мэри.'),
          ('Тэмүүлэнгийн утас', 'Даниелийн утас'),
          ('Болорын нэг өдөр', 'Изабелийн нэг өдөр'),
          ('харин Ану дуусгасан', 'харин Элла дуусгасан')]
