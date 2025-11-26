from fastapi import APIRouter

from app.schemas.notifier import NotifierRequest, NotifierResponse
from app.agents.notifier_agent import build_notifications

router = APIRouter()


@router.post("/check", response_model=NotifierResponse)
def check_notifications(body: NotifierRequest):
    return build_notifications(body)
