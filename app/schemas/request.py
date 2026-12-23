from pydantic import BaseModel,Field

class FlashcardRequest(BaseModel):
    notes :str =Field(min_length=1)
    count :int =  Field(default=5,ge=1,lt=20)
 
class QuizRequest(BaseModel):
    notes:str=Field(min_length=1)
    count:int=Field(default=5,ge=1,le=20)
    