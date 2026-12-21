from app.schemas.quiz import QuizResponse
from app.core.llm import get_model
from langchain.tools import tool

@tool
def generate_quiz(
    notes: str, count: int = 5
) -> QuizResponse:
   """Generate multiple-choice questions from the provided study notes."""

   model = get_model()
   structured_model = model.with_structured_output(QuizResponse)
   prompt = f"""
   You are an AI study assistant.

   Generate exactly {count} multiple-choice questions
   based on the provided study notes.

   Instructions:
   - Use only the information provided in the notes.
   - Each question must have exactly four distinct options.
   - Each question must have only one correct answer.
   - The correct answer must exactly match one of the options.
   - Provide a short explanation of why the answer is correct.
   - Avoid duplicate questions.
   - Keep questions clear and concise.
   - Do not make up information.

 Study notes:
  {notes}
 """
   response = structured_model.invoke(prompt)
   return response


