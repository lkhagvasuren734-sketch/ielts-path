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

WRITING = {
    1: [t1("The graph shows the average number of hours per week that teenagers in one country spent on four activities between 2000 and 2020.", LINE_1),
        t2("Some people think that the best way to reduce traffic in cities is to ban private cars from the city centre. To what extent do you agree or disagree?")],
    2: [t1("The two plans show the ground floor of a town library before and after a refurbishment.", PLAN_2),
        t2("Some people believe that children should start learning a foreign language at primary school. Others think it is better to wait until secondary school. Discuss both views and give your own opinion.")],
    3: [t1("The diagram shows the process by which used glass bottles are recycled into new bottles.", PROC_3),
        t2("In many countries, more and more people are choosing to live alone. Do the advantages of this trend outweigh the disadvantages?")],
}
