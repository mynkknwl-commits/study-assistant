from app.tools.quiz import generate_quiz
from app.tools.evaluate import evaluate_quiz


def main():

    notes = """
    Python is a high-level programming language.
    It was created by Guido van Rossum in 1991.
    Python supports object-oriented programming.
    Python uses dynamic typing.
    """

    quiz = generate_quiz(notes, count=3)

    print(f"\nTopic: {quiz.topic}")

    student_answers = []

    for i, question in enumerate(quiz.questions, start=1):

        print(f"\nQuestion {i}: {question.question}")

        for j, option in enumerate(question.options, start=1):
            print(f"{j}. {option}")

        while True:
            choice = input("Enter your answer (1-4): ")

            if choice in ["1", "2", "3", "4"]:
                break

            print("Invalid choice. Try again.")

        student_answers.append(
            question.options[int(choice) - 1]
        )

    result = evaluate_quiz(quiz, student_answers)

    print("\n--- Quiz Result ---")
    print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
