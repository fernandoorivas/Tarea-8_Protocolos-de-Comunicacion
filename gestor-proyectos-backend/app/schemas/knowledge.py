from typing import Optional, List
from pydantic import BaseModel

class QuestionRequest(BaseModel):
    question: str
    project_id: Optional[str] = None  

class AnswerResponse(BaseModel):
    answer: str
    used_project_id: Optional[str] = None
    used_sources: Optional[List[str]] = None