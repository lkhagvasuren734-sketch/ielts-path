"""IELTS Writing sets with the task types of the real test (all prompts, figures and numbers are our own):
Task 1 = line graph, bar chart, pie charts, before/after plan or process diagram; Task 2 = opinion, discussion,
advantages/disadvantages, two-part question or problem/solution essay."""
from app.seed.ielts_sets_lib import writing_part
from app.seed.ielts_writing_figs import bar_chart, line_chart, pie_pair, plan_pair, process

SUM = "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."


def t1(prompt, svg):
    p = writing_part(1, f"{prompt} {SUM}")
    p["figure_svg"] = svg
    return p


def t2(prompt):
    return writing_part(2, prompt)


# Set 1 ---------------------------------------------------------------------------------------------------------
LINE_1 = line_chart("Average hours per week spent on four activities by teenagers, 2000-2020", [2000, 2005, 2010, 2015, 2020],
                    [("Watching TV", [14, 13, 11, 8, 6]), ("Using the internet", [2, 6, 11, 16, 19]), ("Playing sport", [7, 7, 6, 6, 8]), ("Reading for pleasure", [5, 4, 4, 3, 2])],
                    20, 5, "Hours per week")
# Set 2 ---------------------------------------------------------------------------------------------------------
BEFORE_2 = [(10, 10, 130, 90, "Reception", "#fde8d8"), (150, 10, 170, 90, "Book shelves", "#e3efd8"), (10, 110, 130, 80, "Toilets", "#e8e8f5"),
            (150, 110, 170, 80, "Reading area", "#d8e8f5"), (10, 200, 310, 90, "Book shelves", "#e3efd8")]
AFTER_2 = [(10, 10, 90, 90, "Reception", "#fde8d8"), (110, 10, 210, 90, "Cafe", "#fff2c2"), (10, 110, 100, 80, "Toilets", "#e8e8f5"),
           (120, 110, 200, 80, "Computer zone", "#d8f0ee"), (10, 200, 150, 90, "Book shelves", "#e3efd8"), (170, 200, 150, 90, "Reading area", "#d8e8f5")]
PLAN_2 = plan_pair("Ground floor of a town library before and after refurbishment", "Before", "After", BEFORE_2, AFTER_2)
# Set 3 ---------------------------------------------------------------------------------------------------------
PROC_3 = process("How glass bottles are recycled", ["Used bottles are collected from bins", "Bottles are sorted by colour", "Bottles are crushed into small pieces",
                                                      "Pieces are cleaned and filtered", "Glass is melted in a furnace at 1,500 degrees", "Molten glass is shaped in moulds",
                                                      "New bottles are cooled slowly", "Bottles are checked and delivered"])

# Sets 4-10 -----------------------------------------------------------------------------------------------------
BAR_4 = bar_chart("Percentage of adults who took part in four types of adult education, 2010 and 2022", ["Languages", "Computing", "Cooking", "Business skills"],
                  [("2010", [18, 25, 9, 22]), ("2022", [24, 17, 21, 30])], 40, 10, "Percentage of adults")
PIE_5 = pie_pair("Sources of electricity in one country (%)", "1995", "2023",
                 [("Coal", 52), ("Gas", 28), ("Nuclear", 14), ("Renewables", 6)], [("Coal", 12), ("Gas", 31), ("Nuclear", 17), ("Renewables", 40)])
BEFORE_6 = [(10, 10, 310, 60, "Main road", "#e5e5e5"), (10, 80, 90, 80, "Farm", "#e3efd8"), (110, 80, 100, 80, "Houses", "#fde8d8"), (220, 80, 100, 80, "Houses", "#fde8d8"),
            (10, 170, 150, 120, "Fields", "#eef5df"), (170, 170, 150, 120, "Woodland", "#cfe5cf")]
AFTER_6 = [(10, 10, 310, 60, "Main road (widened)", "#e5e5e5"), (10, 80, 90, 80, "Supermarket", "#fff2c2"), (110, 80, 100, 80, "Houses", "#fde8d8"), (220, 80, 100, 80, "Flats", "#f5d8e8"),
           (10, 170, 150, 120, "Car park", "#e8e8f5"), (170, 170, 150, 120, "Woodland", "#cfe5cf")]
PLAN_6 = plan_pair("The village of Millbrook in 1990 and today", "1990", "Today", BEFORE_6, AFTER_6)
LINE_7 = line_chart("Percentage of households in one country with each type of heating, 1980-2020", [1980, 1990, 2000, 2010, 2020],
                    [("Coal or wood", [45, 30, 16, 8, 4]), ("Gas", [30, 42, 52, 55, 48]), ("Electricity", [20, 24, 28, 31, 38]), ("Heat pump", [0, 0, 1, 3, 9])], 60, 10, "Percentage of households")
PROC_8 = process("How chocolate is made from cocoa beans", ["Cocoa pods are picked by hand", "Beans are removed and left to ferment for a week", "Beans are dried in the sun",
                                                          "Beans are roasted and the shells removed", "Beans are ground into a thick paste", "Sugar and milk are added to the paste",
                                                          "Mixture is stirred and heated for hours", "Chocolate is cooled in moulds and wrapped"])
BAR_9 = bar_chart("Average monthly spending of students in two cities (pounds)", ["Rent", "Food", "Transport", "Leisure", "Books"],
                  [("City A", [420, 180, 60, 90, 40]), ("City B", [310, 200, 95, 120, 55])], 500, 100, "Pounds per month")
BEFORE_10 = [(10, 10, 310, 70, "Sea", "#cfe3f5"), (10, 90, 100, 90, "Beach", "#fdf0c8"), (120, 90, 200, 90, "Fishing village", "#fde8d8"), (10, 190, 310, 100, "Forest", "#cfe5cf")]
AFTER_10 = [(10, 10, 310, 70, "Sea", "#cfe3f5"), (10, 90, 100, 90, "Beach", "#fdf0c8"), (120, 90, 100, 90, "Hotel", "#f5d8e8"), (230, 90, 90, 90, "Harbour", "#d8e8f5"),
            (10, 190, 150, 100, "Car park", "#e8e8f5"), (170, 190, 150, 100, "Forest (smaller)", "#cfe5cf")]
PLAN_10 = plan_pair("An island before and after tourist development", "Before", "After", BEFORE_10, AFTER_10)

WRITING = {
    1: [t1("The graph shows the average number of hours per week that teenagers in one country spent on four activities between 2000 and 2020.", LINE_1),
        t2("Some people think that the best way to reduce traffic in cities is to ban private cars from the city centre. To what extent do you agree or disagree?")],
    2: [t1("The two plans show the ground floor of a town library before and after a refurbishment.", PLAN_2),
        t2("Some people believe that children should start learning a foreign language at primary school. Others think it is better to wait until secondary school. Discuss both views and give your own opinion.")],
    3: [t1("The diagram shows the process by which used glass bottles are recycled into new bottles.", PROC_3),
        t2("In many countries, more and more people are choosing to live alone. Do the advantages of this trend outweigh the disadvantages?")],
    4: [t1("The chart shows the percentage of adults in one country who took part in four types of adult education in 2010 and 2022.", BAR_4),
        t2("Many adults return to education later in life. Why do you think they do this? Do you think this is a positive or negative development?")],
    5: [t1("The pie charts show the sources of the electricity produced in one country in 1995 and 2023.", PIE_5),
        t2("In many cities, noise is a serious problem for residents. What are the causes of this problem, and what measures could be taken to reduce it?")],
    6: [t1("The plans show the village of Millbrook in 1990 and how it looks today.", PLAN_6),
        t2("Some people think that the best way to improve public health is to increase the number of sports facilities. Others think that other measures are more important. Do you agree or disagree?")],
    7: [t1("The graph shows the percentage of households in one country that used each of four types of heating between 1980 and 2020.", LINE_7),
        t2("Some people say that museums and art galleries should be free for everyone. Others believe visitors should pay. Discuss both views and give your own opinion.")],
    8: [t1("The diagram shows how chocolate is made from cocoa beans.", PROC_8),
        t2("Nowadays many people buy products online instead of in local shops. Do the advantages of this trend outweigh the disadvantages?")],
    9: [t1("The chart shows the average monthly spending of students in two cities on five items.", BAR_9),
        t2("Some young people leave their home town to study or work in another country. What are the reasons for this? Is it a positive or negative development for the home country?")],
    10: [t1("The plans show an island before and after it was developed for tourism.", PLAN_10),
         t2("Many people believe that tourism damages the environment of popular places. What problems does tourism cause, and what can be done to solve them?")],
}
