# ===== PYTHON QUIZ SYSTEM =====

# Function to load questions
def load_questions():
    questions = [
        ("Which data type is immutable in Python?",
         "List", "Dictionary", "Tuple", "Set", "C"),

        ("Which keyword is used to define a function?",
         "func", "define", "def", "function", "C"),

        ("Which loop is used for iteration?",
         "for", "loop", "repeat", "iterate", "A"),

        ("Which symbol is used for comments?",
         "//", "#", "/*", "--", "B"),

        ("Which function takes user input?",
         "print()", "input()", "read()", "scan()", "B"),

        ("Which data structure stores key-value pairs?",
         "List", "Tuple", "Dictionary", "Set", "C"),

        ("Which operator is used for exponent?",
         "*", "**", "^", "//", "B"),

        ("Python is a ____ language.",
         "Compiled", "Interpreted", "Assembly", "Machine", "B"),

        ("Which keyword is used for conditions?",
         "if", "for", "while", "def", "A"),

        ("Which function displays output?",
         "show()", "display()", "print()", "write()", "C")
    ]
    return questions


# Function to display question
def display_question(question_data, q_no):
    print("\nQ", q_no, ":", question_data[0])
    print("A.", question_data[1])
    print("B.", question_data[2])
    print("C.", question_data[3])
    print("D.", question_data[4])


# Function to get answer
def get_answer():
    while True:
        answer = input("Your Answer (A/B/C/D): ").upper()

        if answer in ["A", "B", "C", "D"]:
            return answer
        else:
            print("Invalid Input! Enter A, B, C or D.")


# Function to calculate grade
def calculate_grade(percent):
    if percent >= 80:
        return "A+"
    elif percent >= 70:
        return "A"
    elif percent >= 60:
        return "B+"
    elif percent >= 50:
        return "B"
    else:
        return "F"


# Function to show wrong answers
def show_wrong_answers(wrong_answers):
    if wrong_answers:
        print("\n===== WRONG ANSWERS =====")

        for item in wrong_answers:
            print("Question :", item[0])
            print("Correct Answer :", item[1])
            print()


# Function to show report
def show_report(name, roll, score, total, percent, grade):
    print("\n====== RESULT REPORT ======")
    print("Name    :", name)
    print("Roll No :", roll)
    print("Score   :", score, "/", total)
    print("Percent :", round(percent, 2), "%")
    print("Grade   :", grade)

    if percent >= 50:
        print("Result  : PASS")
    else:
        print("Result  : FAIL")


# Function to evaluate quiz
def evaluate_quiz():
    name = input("Enter Student Name: ")
    roll = int(input("Enter Roll Number: "))

    questions = load_questions()

    score = 0
    wrong_answers = []

    for i, q in enumerate(questions, start=1):

        display_question(q, i)

        answer = get_answer()

        if answer == q[5]:
            score += 1
            print("✓ Correct!")
        else:
            print("✗ Incorrect!")
            wrong_answers.append((q[0], q[5]))

    total = len(questions)

    percent = (score / total) * 100

    grade = calculate_grade(percent)

    show_report(name, roll, score, total, percent, grade)

    show_wrong_answers(wrong_answers)


# Main Program
evaluate_quiz()