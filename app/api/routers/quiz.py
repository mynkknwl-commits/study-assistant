from fastapi import APIRouter,HTTPException
from app.schemas.quiz import PublicQuizQuestion, PublicQuizResponse
from app.schemas.request import QuizRequest,QuizSubmissionRequest
from app.tools.quiz import generate_quiz
from app.services.quiz_store import save_quiz
from app.schemas.evaluation import EvaluationResponse
from app.tools.evaluate import evaluate_quiz
from app.services.quiz_store import get_quiz

router = APIRouter(prefix="/quiz", tags=["Quiz"])


@router.post("/generate", response_model=PublicQuizResponse)
def create_quiz(request: QuizRequest):

    response = generate_quiz.invoke({
        "notes": request.notes,
        "count": request.count
    })

    quiz_id = save_quiz(response)

    return PublicQuizResponse(
        quiz_id=quiz_id,
        topic=response.topic,
        questions=[
            PublicQuizQuestion(
                question=q.question,
                options=q.options
            )
            for q in response.questions
        ]
    )


@router.post("/submit", response_model=EvaluationResponse)
def submit_quiz(request: QuizSubmissionRequest):

    try:
        quiz = get_quiz(request.quiz_id)

    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

    try:
        result = evaluate_quiz(quiz, request.student_answers)

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    return result