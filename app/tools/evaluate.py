from app.schemas.quiz import QuizResponse
from app.schemas.evaluation import AnswerResult, EvaluationResponse


def evaluate_quiz(
    quiz: QuizResponse,
    student_answers: list[str]
) -> EvaluationResponse:

    total_questions = len(quiz.questions)

    if len(student_answers) != total_questions:
        raise ValueError("Number of answers must match questions")

    results = []
    correct_answers = 0

    for question, answer in zip(quiz.questions, student_answers):

        is_correct = answer == question.correct_answer

        if is_correct:
            correct_answers += 1

        result = AnswerResult(
            question=question.question,
            student_answer=answer,
            correct_answer=question.correct_answer,
            is_correct=is_correct,
            explanation=question.explanation
        )

        results.append(result)

    incorrect_answers = total_questions - correct_answers

    percentage = (correct_answers / total_questions) * 100

    return EvaluationResponse(
        topic=quiz.topic,
        total_questions=total_questions,
        correct_answers=correct_answers,
        incorrect_answers=incorrect_answers,
        percentage=round(percentage, 2),
        results=results
    )
