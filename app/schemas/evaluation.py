from pydantic import BaseModel, Field


class AnswerResult(BaseModel):
    question: str
    student_answer: str
    correct_answer: str
    is_correct: bool
    explanation: str


class EvaluationResponse(BaseModel):
    topic: str
    total_questions: int = Field(ge=0)
    correct_answers: int = Field(ge=0)
    incorrect_answers: int = Field(ge=0)
    percentage: float = Field(ge=0, le=100)
    results: list[AnswerResult]