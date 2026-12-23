from app.services.pdf_service import extract_pdf_text
from app.agents.study_agent import get_study_agent
from groq import (
    RateLimitError,
    APIConnectionError,
    AuthenticationError,
    APIStatusError
)
from app.services.quiz_service import conduct_quiz

while True:
    file = input("Enter the PDF  file path").strip()
    try:
        notes = extract_pdf_text(file)
        print("PDF loaded successfully.")
        break

    except ValueError as e:
        print(f"Error: {e}")

user_request = input("What would you like to generate? ")

config = {
    "configurable":{
        "thread_id":"1"
    }
}
agent = get_study_agent()
try:
    if "quiz" in user_request.lower():
        conduct_quiz(notes)
    else:
        response = agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": f"Study notes:\n{notes}\n\nRequest: {user_request}"
                    }
                ]
            },
            config=config
        )

        print(response["messages"][-1].content)

except RateLimitError:
    print("Rate limit exceeded. Try again later.")

except APIConnectionError:
    print("API connection Problem. Check your Internet connection and Try again later.")

except AuthenticationError:
    print("Invalid API key . Retry again.")

except APIStatusError as e:
    print(f"API request failed: {e.status_code}")

    if e.status_code == 413:
        print("Request too large. Please use a smaller PDF.")
    else:
        print("Please try again later.")

