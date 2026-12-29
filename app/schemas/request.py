from pydantic import BaseModel,Field

class FlashcardRequest(BaseModel):
    notes :str =Field(min_length=1)
    count :int =  Field(default=5,ge=1,lt=20)
 
class QuizRequest(BaseModel):
    notes:str=Field(min_length=1)
    count:int=Field(default=5,ge=1,le=20)

class QuizSubmissionRequest(BaseModel):
    quiz_id :str = Field(min_length=1)
    student_answers:list[str]=Field(min_length=1)

class SummaryRequest(BaseModel):
    notes:str=Field(min_length=10)

class AgentRequest(BaseModel):
    message:str=Field(min_length=1)
    notes:str=Field(min_length=12)
    thread_id:str=Field(min_length=1)