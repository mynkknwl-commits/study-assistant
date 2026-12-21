from app.core.llm import get_model
from app.schemas.summary import SummaryResponse
from langchain.tools import tool
@tool
def generate_summary(
    notes:str
) -> SummaryResponse:
  """Generate a concise summary and key points from study notes."""
  model = get_model()
  structured_model = model.with_structured_output(SummaryResponse)
  prompt = f"""
You are an AI study assistant.

Generate a structured summary based on the provided study notes.

Instructions:
- Identify the main topic of the notes.
- Generate a clear and concise summary.
- Extract at least three important key points.
- Extract at least three relevant keywords.
- Classify the difficulty as Beginner, Intermediate, or Advanced.
- Use simple and understandable language.
- Use only the information provided in the notes.
- Do not invent information.
- Avoid unnecessary repetition.

Study notes:
{notes}
"""
  response = structured_model.invoke(prompt)

  return response
