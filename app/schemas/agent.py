from pydantic import BaseModel,Field

class AgentResponse(BaseModel):
    thread_id:str=Field(min_length=1)
    response:str=Field(min_length=1)