from app.services.pdf_service import extract_pdf_text
from app.agents.study_agent import get_study_agent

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
response =agent.invoke(
    {"messages":[
        {"role":"user",
        "content":f"Study notes:\n{notes}\n\nRequest: {user_request}"}
    ]
    },
    config=config
)

print(response["messages"][-1].content)