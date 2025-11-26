from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel


class NotifierRequest(BaseModel):
    days_ahead: int = 7
    project_id: Optional[str] = None


class Notification(BaseModel):
    project_id: str
    project_title: str
    subject: Optional[str] = None
    final_deadline: datetime
    days_to_deadline: int
    progress: float
    message: str


class NotifierResponse(BaseModel):
    notifications: List[Notification]
