from app.tools.quiz import  generate_quiz
from app.tools.evaluate import evaluate_quiz

def conduct_quiz(notes:str,count:int=5):
    student_answer = []
    quiz = generate_quiz.invoke({
    "notes": notes,
    "count": count
})
    print(quiz.topic)

    for i,question in enumerate(quiz.questions,start=1):
      print(f"\n{i}.{question.question}")

      for j,option in enumerate(question.options,start=1):
        print(f"\n{j}. {option}")

      
     
      while True:
        try:
         choice = int(input("Your answer (1-4): "))

         if 1 <= choice <=4:
            selected_answer = question.options[choice - 1]
            student_answer.append(selected_answer)
            break

         else:
           print("Please enter a number between 1 and 4.")

        except ValueError:
           print("Please enter a valid number.")

    result = evaluate_quiz(quiz,student_answer)
    print("\n========== QUIZ RESULT ==========")

    print(f"Topic: {result.topic}")
    print(f"Total Questions: {result.total_questions}")
    print(f"Correct Answers: {result.correct_answers}")
    print(f"Incorrect Answers: {result.incorrect_answers}")
    print(f"Percentage: {result.percentage:.2f}%")

    return result