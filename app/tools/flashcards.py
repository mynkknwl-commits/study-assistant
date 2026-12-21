from langchain.tools import tool
from app.core.llm import get_model
from app.schemas.flashcard import FlashcardResponse


@tool
def generate_flashcards(
    notes: str, count: int = 5
) -> FlashcardResponse:
    """Generate study flashcards from the provided notes."""
    model = get_model()

    structured_model = model.with_structured_output(
        FlashcardResponse
    )

    prompt = f"""
    You are an AI study assistant.

    Generate exactly {count} flashcards from the notes below.

    Instructions:
    - Use only the provided notes.
    - Keep questions clear and concise.
    - Provide accurate and short answers.
    - Avoid duplicate questions.

    Notes:
    {notes}
    """

    response = structured_model.invoke(prompt)

    return response