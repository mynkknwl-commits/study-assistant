
from pydantic import BaseModel,Field,model_validator

class QuizQuestion(BaseModel):

    question:str=Field(
        description="Question based on notes")
    options:list[str]=Field(
        min_length=4,max_length=4
        ,description="Exactly 4 options")
    correct_answer:str=Field(
        description="Correct Option")
    explanation:str=Field(
        description="Why the answe is correct")
    @model_validator(mode="after")
    def check_not_identical(self):
        if self.correct_answer not in self.options:
            raise ValueError("Correct answe must exist in options")
        return self

class QuizResponse(BaseModel):
    topic:str=Field(
        description="Topics of these notes")
    questions:list[QuizQuestion]=Field(
        min_length=1,description="At least one question")


class PublicQuizQuestion(BaseModel):
    question:str= Field(min_length=1)
    options:list[str] =Field(min_length=4,max_length=4)

class PublicQuizResponse(BaseModel):
    quiz_id:str=Field(min_length=1)
    topic:str=Field(min_length=1)
    questions:list[PublicQuizQuestion]=Field(min_length=1)