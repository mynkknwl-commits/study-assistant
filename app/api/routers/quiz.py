from fastapi import APIRouter
from app.schemas.quiz import QuizResponse
from app.tools.quiz import generate_quiz
from app.schemas.request import QuizRequest


router =APIRouter(prefix="/quiz",tags=["Quiz"])

@router.post("/generate",response_model=QuizResponse)
def create_quiz(request:QuizRequest):
    response = generate_quiz.invoke({
        "notes":request.notes,
        "count":request.count
    })
    return response


