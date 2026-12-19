from pydantic import BaseModel,Field
from typing import Literal

class SummaryResponse(BaseModel):
    topic:str=Field(
        description="Main topic of the notes")
    summary:str=Field(
        description="Concise summary of the notes")
    key_points:list[str]=Field(
        min_length=3,
        description="Important points extracted from the notes")
    keywords:list[str]=Field(
        min_length=3,
        description="Important keywords from notes")
    difficulty:Literal["Beginner","Intermediate","Advanced"]=Field(
        description="Difficulty level of the study material")