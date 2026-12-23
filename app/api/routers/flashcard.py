from fastapi import APIRouter
from app.schemas.request import FlashcardRequest
from app.schemas.flashcard import FlashcardResponse
from app.tools.flashcards import generate_flashcards

router = APIRouter(prefix="/flashcards",tags=["FlashCards"])

@router.post("/generate",response_model=FlashcardResponse)
def create_flashcard(request:FlashcardRequest):
 response = generate_flashcards.invoke({
   
    "notes":request.notes,
    "count":request.count
    }
    
    
 
   )    
 return response