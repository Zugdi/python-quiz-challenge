import random

QUESTIONS = [
    {
        "question": "What is the correct file extension for Python files?",
        "options": [".pt", ".py", ".python", ".p"],
        "answer": ".py",
        "explanation": "Python source files usually use the .py extension.",
    },
    {
        "question": "Which keyword is used to define a function?",
        "options": ["func", "function", "def", "make"],
        "answer": "def",
        "explanation": "Use def to define a function in Python.",
    },
    {
        "question": "What is the result of 3 // 2?",
        "options": ["1.5", "1", "2", "0"],
        "answer": "1",
        "explanation": "// performs floor division.",
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["str", "int", "bool", "list"],
        "answer": "bool",
        "explanation": "The bool type represents True and False values.",
    },
    {
        "question": "How do you add an item to the end of a list?",
        "options": ["add()", "append()", "push()", "insert_end()"],
        "answer": "append()",
        "explanation": "list.append(item) adds an item to the end of a list.",
    },
    {
        "question": "Which symbol starts a single-line comment?",
        "options": ["//", "<!--", "#", "**"],
        "answer": "#",
        "explanation": "A Python comment starts with #.",
    },
    {
        "question": "What does len('Python') return?",
        "options": ["5", "6", "7", "Python"],
        "answer": "6",
        "explanation": "The word Python contains six characters.",
    },
    {
        "question": "Which loop is commonly used to iterate over a sequence?",
        "options": ["repeat", "loop", "for", "each"],
        "answer": "for",
        "explanation": "A for loop iterates over items in a sequence.",
    },
    {
        "question": "What is the result of bool(0)?",
        "options": ["True", "False", "0", "None"],
        "answer": "False",
        "explanation": "Zero is a falsy value in Python.",
    },
    {
        "question": "Which method converts a string to lowercase?",
        "options": ["lower()", "small()", "down()", "casefolded()"],
        "answer": "lower()",
        "explanation": "The str.lower() method returns a lowercase string.",
    },
    {
        "question": "Which collection stores unique items?",
        "options": ["list", "tuple", "set", "dict"],
        "answer": "set",
        "explanation": "A set contains unique elements.",
    },
    {
        "question": "How do you import the math module?",
        "options": ["include math", "using math", "import math", "load(math)"],
        "answer": "import math",
        "explanation": "Use import followed by the module name.",
    },
    {
        "question": "What does range(3) produce when iterated?",
        "options": ["1, 2, 3", "0, 1, 2", "0, 1, 2, 3", "3, 2, 1"],
        "answer": "0, 1, 2",
        "explanation": "range(3) starts at 0 and stops before 3.",
    },
    {
        "question": "Which keyword handles an exception?",
        "options": ["catch", "except", "error", "handle"],
        "answer": "except",
        "explanation": "Python uses try and except for exception handling.",
    },
    {
        "question": "Which operator checks whether two values are equal?",
        "options": ["=", "==", "!=", "==="],
        "answer": "==",
        "explanation": "== compares two values for equality.",
    },
]


def ask_question(number, question):
    print(f"\nQuestion {number}: {question['question']}")
    options = question["options"][:]
    random.shuffle(options)

    for index, option in enumerate(options, start=1):
        print(f"  {index}. {option}")

    while True:
        choice = input("Your answer (1-4): ").strip()
        if choice in {"1", "2", "3", "4"}:
            selected = options[int(choice) - 1]
            break
        print("Please enter a number from 1 to 4.")

    if selected == question["answer"]:
        print("Correct! ✓")
        return 1

    print(f"Not quite. Correct answer: {question['answer']}")
    print(question["explanation"])
    return 0


def play_quiz():
    questions = QUESTIONS[:]
    random.shuffle(questions)
    score = 0

    print("\n" + "=" * 42)
    print("          PYTHON QUIZ CHALLENGE")
    print("=" * 42)
    print(f"You will answer {len(questions)} questions.")
    print("Choose the correct option from 1 to 4.")

    for number, question in enumerate(questions, start=1):
        score += ask_question(number, question)

    percentage = round(score / len(questions) * 100)
    print("\n" + "=" * 42)
    print("                 QUIZ RESULT")
    print("=" * 42)
    print(f"Your score: {score}/{len(questions)} ({percentage}%)")

    if percentage == 100:
        print("Perfect score! Python master!")
    elif percentage >= 70:
        print("Great job! Keep learning Python.")
    elif percentage >= 40:
        print("Good effort. Practice makes progress!")
    else:
        print("Keep practicing. You can do it!")


def main():
    while True:
        play_quiz()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again not in {"y", "yes"}:
            print("Thanks for playing. Happy coding!")
            break


if __name__ == "__main__":
    main()
