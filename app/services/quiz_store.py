from app.schemas.quiz import QuizResponse
from uuid import uuid4

quiz_store: dict[str, QuizResponse] = {}


def save_quiz(quiz: QuizResponse) -> str:
    quiz_id = str(uuid4())
    quiz_store[quiz_id] = quiz

    return quiz_id


def get_quiz(quiz_id: str) -> QuizResponse:
    if quiz_id not in quiz_store:
        raise ValueError("Quiz not found")

    return quiz_store[quiz_id]