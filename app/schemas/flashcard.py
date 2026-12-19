from pydantic import BaseModel,Field

class Flashcard(BaseModel):
    question:str=Field(
        description="Question based on the notes")
    answer:str=Field(
        description="Correct answer based on notes")


class FlashcardResponse(BaseModel):
    topic:str=Field(
        description="Topic of the study notes")
    flashcards:list[Flashcard]=Field(
        min_length=1,
        description="Collection of generated flashcards")