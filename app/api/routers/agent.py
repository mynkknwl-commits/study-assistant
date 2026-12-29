from fastapi import APIRouter
from app.schemas.request import AgentRequest
from app.schemas.agent import AgentResponse
from app.agents.study_agent import get_study_agent

router = APIRouter(prefix="/agent",tags=["Agent"])

agent = get_study_agent()

@router.post("/chat",response_model=AgentResponse)
def chat_agent(request:AgentRequest):
    config = {
        "configurable":
        {
            "thread_id":request.thread_id
        }
    }
    result = agent.invoke({
        "messages":[
            {
            "role":"user",
            "content":f"Study notes:\n{request.notes}\n\nUser request:\n{request.message}"

            }        ]
    },
    config=config
    )
    return AgentResponse(
    thread_id=request.thread_id,
    response=result["messages"][-1].content
)
